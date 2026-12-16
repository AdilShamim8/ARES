/* ============================================================
   AI Research Universe — local progress module (no framework)
   Storage: localStorage only. Progress is DEVICE-SPECIFIC by
   design; no account, no server, no analytics, no sync. The UI
   states this plainly (mission §12: make device-local limits
   clear unless a real sync feature exists).
   Mastery states per learner, per lesson:
     studied | practiced | assessment-passed | deliverable-saved
   (mission §16: never auto-advance a lesson beyond what the
    learner actually did; open-ended work is never auto-graded)
   ============================================================ */
(function () {
  "use strict";
  var KEY = "aiResearchUniverse.progress.v1";
  var CAP = 5 * 1024 * 1024; // guard against quota abuse

  function blank() {
    return {
      schema: 1,
      learner: { displayName: "" },
      lessons: {},        // lessonId -> {studied, practiced, assessmentPassed, deliverableSaved, notes, deliverable, assessmentScore}
      notes: {},          // lessonId -> freeform personal notes
      bookmarks: [],      // lesson ids
      theme: "auto",
      updatedAt: null
    };
  }

  function load() {
    try {
      var raw = localStorage.getItem(KEY);
      if (!raw) return blank();
      var data = JSON.parse(raw);
      if (!data || data.schema !== 1 || typeof data.lessons !== "object") return blank();
      return data;
    } catch (e) { return blank(); }
  }

  function save(data) {
    try {
      data.updatedAt = new Date().toISOString();
      var raw = JSON.stringify(data);
      if (raw.length > CAP) return { ok: false, error: "storage-quota" };
      localStorage.setItem(KEY, raw);
      return { ok: true };
    } catch (e) {
      return { ok: false, error: "storage-unavailable" };
    }
  }

  function lessonRecord(data, id) {
    if (!data.lessons[id]) {
      data.lessons[id] = { studied: false, practiced: false, assessmentPassed: false, deliverableSaved: false, assessmentScore: null, deliverable: "" };
    }
    return data.lessons[id];
  }

  var Progress = {
    get: function () { return load(); },

    setFlag: function (id, flag, value) {
      var data = load(); var rec = lessonRecord(data, id);
      rec[flag] = !!value;
      var r = save(data); Progress.renderAll(); return r.ok;
    },

    setScore: function (id, score, total, passMark) {
      var data = load(); var rec = lessonRecord(data, id);
      rec.assessmentScore = { score: score, total: total, passMark: passMark };
      rec.assessmentPassed = score >= passMark;
      var r = save(data); Progress.renderAll(); return rec.assessmentPassed;
    },

    saveDeliverable: function (id, text) {
      var data = load(); var rec = lessonRecord(data, id);
      rec.deliverable = String(text || "").trim();
      rec.deliverableSaved = rec.deliverable.length > 0;
      var r = save(data); Progress.renderAll(); return rec.deliverableSaved;
    },

    saveNote: function (id, text) {
      var data = load(); data.notes[id] = String(text || "");
      return save(data).ok;
    },

    toggleBookmark: function (id) {
      var data = load();
      var i = data.bookmarks.indexOf(id);
      if (i >= 0) data.bookmarks.splice(i, 1); else data.bookmarks.push(id);
      save(data); Progress.renderAll(); return data.bookmarks.indexOf(id) >= 0;
    },

    exportJSON: function () {
      var data = load();
      return JSON.stringify({ exportedAt: new Date().toISOString(), progress: data }, null, 2);
    },

    importJSON: function (text, merge) {
      var incoming;
      try { incoming = JSON.parse(text); } catch (e) { return { ok: false, error: "invalid-json" }; }
      var p = incoming && incoming.progress ? incoming.progress : incoming;
      if (!p || typeof p.lessons !== "object") return { ok: false, error: "not-progress-file" };
      var data = merge ? load() : blank();
      Object.keys(p.lessons || {}).forEach(function (id) {
        var src = p.lessons[id];
        var rec = lessonRecord(data, id);
        rec.studied = rec.studied || !!src.studied;
        rec.practiced = rec.practiced || !!src.practiced;
        rec.assessmentPassed = rec.assessmentPassed || !!src.assessmentPassed;
        if (src.assessmentScore && (!rec.assessmentScore || src.assessmentScore.score > rec.assessmentScore.score)) rec.assessmentScore = src.assessmentScore;
        if (src.deliverable && src.deliverable.length > (rec.deliverable || "").length) rec.deliverable = src.deliverable;
        rec.deliverableSaved = rec.deliverableSaved || rec.deliverable && rec.deliverable.length > 0;
      });
      Object.keys(p.notes || {}).forEach(function (id) {
        data.notes[id] = merge ? (data.notes[id] || p.notes[id]) : p.notes[id];
      });
      (p.bookmarks || []).forEach(function (id) { if (data.bookmarks.indexOf(id) < 0) data.bookmarks.push(id); });
      var r = save(data); Progress.renderAll();
      return { ok: r.ok, imported: Object.keys(p.lessons || {}).length };
    },

    reset: function () {
      try { localStorage.removeItem(KEY); } catch (e) {}
      Progress.renderAll();
      return true;
    },

    /* Render hooks: pages register elements with data-progress attributes */
    renderAll: function () {
      var data = load();
      document.querySelectorAll("[data-progress-lesson]").forEach(function (el) {
        var id = el.getAttribute("data-progress-lesson");
        var rec = data.lessons[id];
        el.querySelectorAll("[data-state]").forEach(function (st) {
          var name = st.getAttribute("data-state");
          var on = !!(rec && rec[name]);
          st.classList.toggle("on", on);
          // aria-pressed belongs on buttons only; spans report via aria-disabled
          if (st.tagName === "BUTTON") {
            st.setAttribute("aria-pressed", on ? "true" : "false");
          } else {
            st.setAttribute("aria-disabled", on ? "false" : "true");
          }
        });
        el.dispatchEvent(new CustomEvent("progress:updated", { bubbles: true, detail: { lessonId: id, record: rec } }));
      });
      document.querySelectorAll("[data-progress-count]").forEach(function (el) {
        var field = el.getAttribute("data-progress-count");
        var ids = Object.keys(data.lessons);
        el.textContent = String(ids.filter(function (id) { return data.lessons[id][field]; }).length);
      });
    }
  };

  window.ARESProgress = Progress;
  document.addEventListener("DOMContentLoaded", function () { Progress.renderAll(); });
})();

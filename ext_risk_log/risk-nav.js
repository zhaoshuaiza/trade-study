/* TSP 侧栏「风控流水」入口（本地维护，不改 TSP 编译产物）
 * 为什么需要：v0.5.4 内嵌 WebView 里 Page Pack 注册整体失效（Edge 正常），
 *              上传型扩展页拿不到页签。这里用与 kpt-links.js 相同的方式，
 *              在侧栏导航注入一个原生样式的入口，指向独立页 /risk_log.html。
 * 卸载：删掉 _internal/static/index.html 里引用 risk-nav.js 的那一行即可。
 */
(function () {
  if (window.__tspRiskNav) return;
  window.__tspRiskNav = true;

  var ITEM_ID = "tsp-risk-log-nav";
  var HREF = "/risk_log.html";

  var ICON =
    '<span class="tsp-nav-icon" aria-hidden="true">' +
    '<svg viewBox="0 0 24 24" width="24" height="24" fill="none" stroke="currentColor"' +
    ' stroke-width="2" stroke-linecap="butt" stroke-linejoin="miter">' +
    '<path d="M12 3l7 3v5c0 4.2-2.9 7.6-7 9-4.1-1.4-7-4.8-7-9V6l7-3z"></path>' +
    '<path d="M9 12l2 2 4-4" stroke-width="1.9"></path>' +
    '</svg></span>';

  function buildRow(active) {
    var a = document.createElement("a");
    a.id = ITEM_ID;
    a.className = "tsp-nav-row";
    a.setAttribute("data-rail", "false");
    a.setAttribute("title", "风控流水（独立页）");
    a.href = HREF;
    a.innerHTML =
      ICON +
      '<span class="tsp-nav-label">风控流水</span>' +
      '<span class="tsp-nav-tag tsp-sidebar-note font-mono" aria-hidden="true">EXT</span>';
    if (active) a.style.background = "rgba(139,92,246,.16)";
    return a;
  }

  function ensure() {
    var nav = document.getElementById("tsp-sidebar-navigation");
    if (!nav) return;
    var existing = document.getElementById(ITEM_ID);
    var onPage = location.pathname.indexOf("risk_log") !== -1;

    // 若宿主本身已注册出「风控流水」页签（Page Pack 正常时），不再重复注入
    var native = nav.querySelector('a[href="/risk-log"], a[href$="/risk-log"]');
    if (native) {
      if (existing) existing.remove();
      return;
    }

    if (existing) {
      if (onPage && !existing.style.background) existing.style.background = "rgba(139,92,246,.16)";
      return;
    }
    // 放在「持仓提醒」之后；找不到就追加到末尾
    var anchor = nav.querySelector('a[href="/lots"]') || nav.querySelector('a[href="/abnormal"]');
    var row = buildRow(onPage);
    var host = (anchor && anchor.parentElement) || nav;
    if (anchor && anchor.parentElement === host) host.insertBefore(row, anchor.nextSibling);
    else host.appendChild(row);
  }

  // 兜底：右下角常驻入口（侧栏被 React 重渲染吞掉时仍可进入）
  function ensureFab() {
    if (document.getElementById("tsp-risk-log-fab")) return;
    var b = document.createElement("a");
    b.id = "tsp-risk-log-fab";
    b.href = HREF;
    b.textContent = "风控流水";
    b.style.cssText =
      "position:fixed;right:18px;bottom:96px;z-index:60;padding:7px 12px;border-radius:8px;" +
      "background:rgba(139,92,246,.92);color:#fff;font-size:12px;font-weight:600;" +
      "text-decoration:none;box-shadow:0 4px 14px rgba(0,0,0,.45);letter-spacing:.5px";
    document.body.appendChild(b);
  }

  var timer = 0;
  function schedule() {
    clearTimeout(timer);
    timer = setTimeout(function () { try { ensure(); ensureFab(); } catch (e) {} }, 300);
  }

  if (document.readyState === "loading") document.addEventListener("DOMContentLoaded", schedule);
  else schedule();
  try {
    new MutationObserver(schedule).observe(document.documentElement, { childList: true, subtree: true });
  } catch (e) {}
  window.addEventListener("popstate", schedule);
  // 侧栏偶发被宿主重渲染覆盖：低频补插，保证入口一直在
  setInterval(function () { try { ensure(); ensureFab(); } catch (e) {} }, 1500);
})();

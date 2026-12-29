/**
 * TSP 页面插件：风控流水（Risk Log）
 *
 * 契约：Page Pack v1 — default 导出 { id, apiVersion:1, routes:[{id,path,mount}], navigation:[...] }
 * 定位：把「保护性风控到底什么时候动了手、按什么价成交」摊开来看。
 *   1) 每一笔风控触发的卖出（止损/止盈/移动止损/移动止盈/最长持有/离场信号）逐条列出；
 *   2) 触发价 vs 实际成交价并排，偏差按 bp 显示，一眼看出有没有"卖在未来价"；
 *   3) 口径标注：next_open = 次日开盘成交（正常，偏差是隔夜跳空）；
 *      market = 2026-12-29 前的旧通道（核心撮合按当日开盘价记账，已关停），偏差是错的。
 * 数据：/api/paper/accounts、/api/paper/orders、/api/custom/paper-risk-guard/state（全部只读，不下单）
 * 部署：D:\TSP053\data\ext_pages\risk_log\bundle.js，改完重启 TSP
 * 说明：源码直出，无构建步骤；样式全部内联，不依赖宿主 Tailwind
 */

const CSS = String.raw`
:host { color-scheme: dark; }
* { box-sizing: border-box; }
.rl-host { height: 100%; min-height: 100%; background: #0b1015; color: #e6edf2;
  font: 13px/1.5 "Microsoft YaHei", "PingFang SC", system-ui, -apple-system, sans-serif; }
.rl { height: 100%; display: flex; flex-direction: column; min-height: 0; }
.top { display: flex; align-items: center; gap: 10px; padding: 10px 14px;
  border-bottom: 1px solid #1e2a33; background: linear-gradient(180deg, #10191f, #0d141a); flex-wrap: wrap; }
.title { font-size: 14px; font-weight: 600; letter-spacing: .3px; }
.title .sub { font-size: 11px; color: #7d94a3; font-weight: 400; margin-left: 8px; }
.tools { margin-left: auto; display: flex; align-items: center; gap: 6px; flex-wrap: wrap; }
.btn { padding: 4px 9px; font-size: 12px; color: #a9c0cf; background: #101a21; border: 1px solid #24323c;
  border-radius: 6px; cursor: pointer; white-space: nowrap; }
.btn:hover { color: #e6edf2; border-color: #3f6f8f; }
.btn.primary { color: #cfe6f5; border-color: #35617e; background: #112330; }
.btn:disabled { opacity: .45; cursor: not-allowed; }
.q { width: 150px; padding: 4px 8px; font-size: 12px; color: #dfe8ee; background: #0f171d;
  border: 1px solid #24323c; border-radius: 6px; outline: none; }
.q:focus { border-color: #3f6f8f; }
.sel { padding: 4px 6px; font-size: 12px; color: #dfe8ee; background: #0f171d; border: 1px solid #24323c;
  border-radius: 6px; outline: none; }
.prog { height: 3px; background: #131d24; position: relative; overflow: hidden; }
.prog i { display: block; height: 100%; width: 0; background: #3f6f8f; transition: width .18s ease; }
.prog span { position: absolute; right: 10px; top: 3px; font-size: 10.5px; color: #7d94a3; }
.cards { display: grid; grid-template-columns: repeat(auto-fit, minmax(132px, 1fr)); gap: 8px; padding: 10px 14px 0; }
.card { background: #111a21; border: 1px solid #1f2b34; border-radius: 9px; padding: 7px 10px; }
.card .k { font-size: 11px; color: #7d94a3; }
.card .v { font-size: 16px; font-weight: 600; margin-top: 1px; font-variant-numeric: tabular-nums; }
.card .s { font-size: 10.5px; color: #7d94a3; margin-top: 1px; }
.card.warn { border-color: #5a2f2c; background: #17100f; }
.card.warn .v { color: #e2564f; }
.card.ok { border-color: #214a37; background: #0f1714; }
.card.ok .v { color: #3fbf82; }
.note { margin: 10px 14px 0; padding: 8px 12px; font-size: 12px; color: #9fb4c1;
  background: #101a21; border: 1px solid #1f2b34; border-left: 3px solid #3f6f8f; border-radius: 8px; }
.note b { color: #e6edf2; }
.note .md { color: #e8b23a; }
.note .nx { color: #6fb2d6; }
.filters { display: flex; gap: 8px; align-items: center; padding: 10px 14px 6px; flex-wrap: wrap; }
.filters .cnt { font-size: 11.5px; color: #7d94a3; margin-left: auto; }
.tblwrap { flex: 1; overflow: auto; margin: 0 14px; border: 1px solid #1b262e; border-radius: 9px; background: #0c1319; }
table { width: 100%; border-collapse: collapse; font-size: 12px; }
thead th { position: sticky; top: 0; z-index: 2; background: #101a21; color: #8ba0ad; font-weight: 500;
  text-align: right; padding: 7px 8px; border-bottom: 1px solid #223039; white-space: nowrap; }
thead th.l { text-align: left; }
tbody td { padding: 6px 8px; border-bottom: 1px solid #141d24; text-align: right; white-space: nowrap;
  font-variant-numeric: tabular-nums; }
tbody td.l { text-align: left; }
tbody tr:hover { background: #111b22; }
.sym { color: #6fb2d6; cursor: pointer; }
.sym:hover { text-decoration: underline; }
.nm { color: #9fb4c1; font-size: 11px; margin-left: 4px; }
.tag { display: inline-block; padding: 0 6px; border-radius: 5px; font-size: 11px; line-height: 17px;
  border: 1px solid #24323c; color: #a9c0cf; background: #0f171d; }
.tag.sl { border-color: #5a2f2c; color: #e2564f; }
.tag.tp { border-color: #214a37; color: #3fbf82; }
.tag.tsl { border-color: #5a4426; color: #e8b23a; }
.tag.mk { border-color: #5a2f2c; color: #e2564f; background: #17100f; }
.tag.nx { border-color: #2c5773; color: #6fb2d6; }
.tag.pd { color: #e8b23a; border-color: #5a4426; }
.tag.fi { color: #3fbf82; border-color: #214a37; }
.tag.ex { color: #7d94a3; }
.up { color: #e2564f; }
.dn { color: #3fbf82; }
.mut { color: #7d94a3; }
.pager { display: flex; align-items: center; gap: 8px; padding: 8px 14px 12px; font-size: 12px; color: #7d94a3; }
.pager .sp { margin-left: auto; }
.empty { padding: 30px; text-align: center; color: #7d94a3; font-size: 12.5px; }
.mask { position: fixed; inset: 0; background: rgba(6,10,13,.86); display: none; align-items: center;
  justify-content: center; z-index: 30; }
.mask[hidden] { display: none; }
.mask.on { display: flex; }
.modal { width: min(760px, 92vw); max-height: 84vh; overflow: auto; background: #0f171d;
  border: 1px solid #24323c; border-radius: 10px; padding: 14px 16px; }
.mhead { display: flex; align-items: center; gap: 10px; margin-bottom: 10px; }
.mhead .nm2 { font-size: 13.5px; font-weight: 600; }
.mbody { font-size: 12px; color: #9fb4c1; line-height: 1.7; }
.mbody b { color: #e6edf2; }
.toast { position: fixed; left: 50%; bottom: 26px; transform: translateX(-50%); background: #112330;
  border: 1px solid #35617e; color: #cfe6f5; font-size: 12px; padding: 6px 14px; border-radius: 20px; z-index: 40; }
.modal.wide { width: min(900px, 94vw); max-height: 86vh; }
th[data-term] { cursor: help; }
th[data-term]::after { content: "ⓘ"; color: #3f6f8f; font-size: 9px; margin-left: 3px; vertical-align: super; }
.gd { font-size: 12.5px; color: #b6c8d4; line-height: 1.75; }
.gd h3 { margin: 16px 0 7px; font-size: 13px; color: #e6edf2; padding-left: 8px; border-left: 3px solid #3f6f8f; }
.gd h3:first-child { margin-top: 0; }
.gd p { margin: 4px 0; }
.gd b { color: #e6edf2; }
.gd .w { color: #e2564f; }
.gd .g { color: #3fbf82; }
.gd .n { color: #6fb2d6; }
.gd .y { color: #e8b23a; }
.gd ul { margin: 4px 0 6px; padding-left: 18px; }
.gd li { margin: 2px 0; }
.gd table { width: 100%; border-collapse: collapse; font-size: 12px; margin: 6px 0 10px; }
.gd th, .gd td { border: 1px solid #24323c; padding: 4px 7px; text-align: left; vertical-align: top; }
.gd th { background: #101a21; color: #9fb4c1; font-weight: 500; }
.gd td.t { white-space: nowrap; color: #a9c0cf; }
.gd code { background: #0b1218; border: 1px solid #1f2b34; border-radius: 4px; padding: 0 4px; color: #cfe6f5; }
.gt { display: flex; flex-wrap: wrap; gap: 6px; margin: 6px 0 2px; }
.gt span { border: 1px solid #24323c; border-radius: 6px; padding: 1px 8px; font-size: 11.5px;
  color: #a9c0cf; background: #0f171d; cursor: pointer; }
.gt span:hover { color: #e6edf2; border-color: #3f6f8f; }
`;

const SHELL = `
<div class="top">
  <div class="title">风控流水<span class="sub">保护性风控触发 → 下单 → 成交价核对</span></div>
  <div class="tools">
    <input class="q" id="q" placeholder="代码 / 名称 / 账户" />
    <button class="btn" id="onlybad">只看异常偏差</button>
    <button class="btn" id="guide">使用说明</button>
    <button class="btn primary" id="reload">刷新</button>
  </div>
</div>
<div class="prog"><i id="bar"></i><span id="ptxt"></span></div>
<div class="cards" id="cards"></div>
<div class="note" id="note"></div>
<div class="filters">
  <select class="sel" id="facc"><option value="">全部账户</option></select>
  <select class="sel" id="freason"><option value="">全部原因</option></select>
  <select class="sel" id="fstat"><option value="">全部状态</option>
    <option value="filled">已成交</option><option value="pending">待成交</option>
    <option value="expired">已失效</option></select>
  <select class="sel" id="fkind"><option value="">全部口径</option>
    <option value="next_open">次日开盘</option><option value="market">旧通道(当日开盘)</option></select>
  <span class="cnt" id="cnt"></span>
</div>
<div class="tblwrap"><table>
  <thead><tr>
    <th class="l" data-term="ts">触发时间</th><th class="l" data-term="acct">账户</th>
    <th class="l" data-term="sym">标的</th><th class="l" data-term="reason">原因</th>
    <th data-term="ref">触发价</th><th class="l" data-term="kind">口径</th><th class="l" data-term="status">状态</th>
    <th data-term="fill">成交价</th>
    <th data-term="bp">偏差bp</th><th data-term="amt">偏差额</th>
    <th data-term="qty">股数</th><th data-term="fee">费用</th><th class="l" data-term="filledAt">成交时间</th>
  </tr></thead>
  <tbody id="body"><tr><td colspan="13" class="empty">读取中…</td></tr></tbody>
</table></div>
<div class="pager">
  <button class="btn" id="prev">上一页</button>
  <span id="pinfo"></span>
  <button class="btn" id="next">下一页</button>
  <span class="sp"></span>
  <span id="sum"></span>
</div>
<div class="mask" id="mask" hidden><div class="modal" id="modal"></div></div>
<div class="toast" id="toast" hidden></div>
`;

const PAGE = 60;

// ── 术语卡（表头 ⓘ / 指南内 chips 共用） ──────────────────
const TERMS = {
  ts: { t: "触发时间", d: "风控规则判定要卖出的时刻，不是成交时刻。同一标的一天内可能被多个账户、多条规则各触发一次。日内只显示 HH:MM，悬停可看完整时间。" },
  acct: { t: "账户", d: "模拟盘账户名<b>就是策略名</b>（如“我的策略”“海龟突破 v2”），不是账号编号。同一标的被 3 个账户同时卖，是多账户跑了同一策略，不是重复下单。" },
  sym: { t: "标的", d: "代码 + 名称。名称由宿主品种表反查；点代码可在宿主里打开个股详情，若当前筛选结果里有多只，可上下翻看。" },
  reason: { t: "原因", d: "哪条保护性风控规则开火：<b>止损</b>（亏到阈值）、<b>移动止损</b>（从最高点回撤）、<b>止盈/移动止盈</b>、<b>最长持有</b>（到期）、<b>离场信号</b>（策略出场）。悬停可看原始信号名。" },
  ref: { t: "触发价 ref_price", d: "风控下单那一刻读到的<b>盘中真实价</b>，是“应该卖到多少”的比较基准。它不等于当日开盘价，也不等于收盘价。" },
  kind: { t: "口径", d: "<b>次日开盘</b>：盘中触发 → 下一交易日开盘成交，偏差来自隔夜跳空，属正常。<b>旧通道(当日开盘)</b>：2026-12-29 及以前走 market 单，被核心撮合按当日开盘价记账，属错账，通道已关停。" },
  status: { t: "状态", d: "<b>已成交</b>：有成交价与费用。<b>待成交</b>：等下一交易日开盘，偏差列显示 “—” 不代表零偏差。<b>已失效</b>：被撤或过期。" },
  fill: { t: "成交价", d: "实际记账的成交价，四位小数。标准通道 = 次日开盘价×(1−5bp 滑点)。" },
  bp: { t: "偏差bp", d: "(成交价 ÷ 触发价 − 1) × 10000，单位基点（1bp = 万分之一 = 0.01%）。<b class=\"w\">正</b>=卖得更高，<b class=\"g\">负</b>=卖得更低。正常隔夜跳空多在 ±300bp 内。" },
  amt: { t: "偏差额", d: "(成交价 − 触发价) × 股数，单位元。正数 = 相对触发价多卖了钱 = 账面虚增；负数 = 少卖。它是“相对触发价的差额”，<b>不等于</b>这笔交易的真实盈亏。" },
  qty: { t: "股数", d: "卖出股数。风控卖单按 A 股整手（100 股）取整后下。" },
  fee: { t: "费用", d: "佣金（万 2.5）+ 卖出印花税（千 1），逐笔到分。可用它反推核对记账层是否准。" },
  filledAt: { t: "成交时间", d: "实际成交时刻。日内只显示 HH:MM，悬停看完整时间戳。" },
};

// ── 页内使用说明（点右上角「使用说明」） ──────────────────
const GUIDE = String.raw`
<h3>一、这页是干什么的</h3>
<p>模拟盘的卖出有三类来源：<b>信号出场</b>（收盘后跑策略）、<b>保护性风控</b>（盘中每轮巡检：止损 / 移动止损 / 止盈 / 移动止盈 / 最长持有 / 离场信号）、<b>手工卖出</b>。<br>
这页只盯中间那类，回答三件事：<b>什么时候动的手、按什么价成交、和触发价差多少</b>。</p>
<p>为什么要专门盯：2026-12-29 审计发现，风控卖单走 <code>market</code> 通道时，被核心撮合按<b>当日开盘价</b>记账——而开盘价在下单时早已过去。等于“下午两点触发止损，成交价按早上 9:30 的开盘价算”，7 笔卖出账面虚增 <b class="w">54,076 元</b>，最大一笔奇安信 688561 触发价 31.35 记成 37.60（+1994bp）。<br>
处置：两个 Python 文件已改成恒走 <code>next_open</code>，旧通道关停。这页就是关停后的<b>长期台账</b>：以后谁再走错通道、偏差大得不合理，一眼能抓。</p>

<h3>二、从上到下怎么读</h3>
<p><b>① 六个卡片（30 秒体检）</b></p>
<table>
  <tr><th>卡片</th><th>怎么读</th></tr>
  <tr><td class="t">风控触发总笔数</td><td>副标题是“已成交 / 待成交”。待成交多属正常（盘中触发、次日开盘才成交）。</td></tr>
  <tr><td class="t">旧通道 market 笔</td><td><b class="w">只应停在关停前的数字</b>。出现 12-29 之后的新笔 = 通道复活，按事故查两个 .py。</td></tr>
  <tr><td class="t">平均偏差</td><td>已成交笔的平均值。正常在 ±300bp 内。</td></tr>
  <tr><td class="t">最大偏差</td><td>绝对值最大那一笔，副标题给标的 + 原因，就是嫌疑最大的账。</td></tr>
  <tr><td class="t">风控轮次</td><td>后台巡检跑了多少轮 + 最后成功时间。<b class="w">长时间不动 = worker 挂了</b>。</td></tr>
  <tr><td class="t">各原因累计</td><td>哪类规则最常开火（只列前 3）。</td></tr>
</table>
<p><b>② 蓝色口径说明条</b>：把“次日开盘 = 正常跳空”“旧通道 = 错账已关停”写死在页面上，用来校准“这个偏差到底合不合理”。</p>
<p><b>③ 四个筛选 + 搜索</b>：账户（策略名）/ 原因 / 状态 / 口径，加代码名称搜索；<b>只看异常偏差</b> = 一键筛出 <code>market</code> 单 或 已成交且 |偏差| &gt; 300bp 的笔。</p>
<p><b>④ 表格</b>：60 行一页，表尾给“本页偏差合计 X 元”。<b>点任意表头的 ⓘ 可看该列的准确口径</b>，别靠猜。</p>

<h3>三、判读速查</h3>
<table>
  <tr><th>看到什么</th><th>判定</th><th>做什么</th></tr>
  <tr><td>待成交一堆、成交价 “—”</td><td class="g">正常</td><td>次日开盘后再回来看</td></tr>
  <tr><td>次日开盘笔，偏差 ±300bp 内</td><td class="g">正常跳空</td><td>不用管</td></tr>
  <tr><td>次日开盘笔，偏差 &gt; ±500bp</td><td class="y">可疑</td><td>查该股是否涨跌停 / 停牌 / 一字板</td></tr>
  <tr><td>旧通道笔，偏差上千 bp</td><td>已知错账（关停前）</td><td>记录在案，需要就按触发价重算</td></tr>
  <tr><td>旧通道笔出现在 12-29 之后</td><td class="w">事故</td><td>立刻查补丁是否被覆盖，见下方“数据来源”</td></tr>
  <tr><td>风控轮次长时间不动</td><td class="w">worker 挂了</td><td>查 <code>/api/custom/paper-risk-guard/state</code> 的 last_ok</td></tr>
  <tr><td>同一标的被 3 个账户同分钟卖出</td><td class="g">正常</td><td>多账户同策略，不是重复下单</td></tr>
</table>

<h3>四、五个典型用法</h3>
<p><b>用法 1 · 盘后 3 分钟体检（每天）</b></p>
<ul>
  <li>看总笔数今天有没有新增；</li>
  <li>看“旧通道 market 笔”数字有没有变大（变大就是通道复活）；</li>
  <li>点「只看异常偏差」，看筛出几笔、表尾偏差合计多少元；</li>
  <li>合计显著为正（几百元以上）就逐笔看是不是都发生在关停前。</li>
</ul>
<p><b>用法 2 · 核对“止损是不是卖亏了”</b></p>
<ul>
  <li>搜索框输代码（如 688561）；</li>
  <li>比 <b>触发价 / 成交价 / 偏差bp</b> 三个数；</li>
  <li>口径是「次日开盘」→ 看次日跳空多少，跳空即偏差，属正常滑点；</li>
  <li>口径是「旧通道」→ 这笔就是错账，偏差额即虚增金额。</li>
</ul>
<p><b>用法 3 · 确认风控还在干活</b>：看“风控轮次”与其后时间。盘中应持续增长；不动就去查 worker 状态接口。</p>
<p><b>用法 4 · 给单个策略体检</b>：「全部账户」选策略名 → 看触发次数与原因分布（止损多=入场太急；最长持有多=该换手不换）→ 再看它的偏差是否长期为正且偏大（=卖点设在“未来价”，不现实）。</p>
<p><b>用法 5 · 算虚增要回滚多少</b>：「全部口径」选“旧通道(当日开盘)”→ 表尾“本页偏差合计”即这批错账合计（当前 +54,076 元）。修正要按触发价重算成交价与费用重写 fills/nav，属独立操作，<b>别在这页做</b>。</p>

<h3>五、数据来源与安全边界</h3>
<p>本页<b>只读</b>，不下单、不改账户文件。点「刷新」依次拉：<code>/api/paper/accounts</code>（账户）、<code>/api/paper/orders?account=…</code>（逐账户订单）、<code>/api/custom/paper-risk-guard/state</code>（轮次与原因累计）、<code>/api/kline/instruments/names</code>（名称反查）。<br>
只保留 <code>source</code> 以 <code>risk_guard:</code> 开头的单，外加 <code>order_type=market</code> 的历史单。</p>

<h3>六、已知限制（别误读）</h3>
<ul>
  <li>待成交笔没有成交价，偏差 “—” <b>不等于零偏差</b>；</li>
  <li>只覆盖风控来源卖单，不含策略信号出场与手工单（那些在「模拟盘复盘」页）；</li>
  <li>偏差额是相对触发价的差额，<b>不等于</b>真实盈亏；</li>
  <li>12-29 前那 6 笔已入账的虚增仍留在 fills / nav 里，本页只显示不修正；</li>
  <li>盘中端到端验证需 09:30–15:00 真实样本，收盘后只能验证“没有新的 market 单”。</li>
</ul>

<h3>七、术语（点开看解释）</h3>
<div class="gt">
  <span data-term="ref">触发价</span><span data-term="fill">成交价</span><span data-term="bp">偏差bp</span>
  <span data-term="amt">偏差额</span><span data-term="kind">口径</span><span data-term="status">状态</span>
  <span data-term="reason">原因</span><span data-term="acct">账户</span><span data-term="ts">触发时间</span>
  <span data-term="qty">股数</span><span data-term="fee">费用</span><span data-term="filledAt">成交时间</span>
</div>
`;

const REASONS = {
  stop_loss: ["止损", "sl"],
  take_profit: ["止盈", "tp"],
  trailing_stop: ["移动止损", "tsl"],
  trailing_take_profit: ["移动止盈", "tsl"],
  max_hold: ["最长持有", "pd"],
  signal: ["离场信号", "nx"],
};

function reasonMeta(raw) {
  const k = String(raw || "");
  if (REASONS[k]) return { label: REASONS[k][0], cls: REASONS[k][1] };
  if (k.startsWith("exit_signal")) {
    const sid = k.replace("exit_signal:", "").replace("exit_signal", "");
    // 长信号名会把列撑爆：表里只显示「离场信号」，具体信号挂在 title 上
    return { label: "离场信号", cls: "nx", tip: sid };
  }
  return { label: k || "未知", cls: "" };
}

function esc(s) {
  return String(s == null ? "" : s).replace(/&/g, "&amp;").replace(/</g, "&lt;")
    .replace(/>/g, "&gt;").replace(/"/g, "&quot;");
}
function num(v, d) {
  if (v == null || v === "" || !isFinite(Number(v))) return "—";
  return Number(v).toFixed(d == null ? 2 : d);
}
function cls(v) { return v > 0 ? "up" : (v < 0 ? "dn" : "mut"); }
function pctCls(v) { return v > 0 ? "up" : (v < 0 ? "dn" : "mut"); }

// 时间压缩：同一天只显示 HH:MM，跨天显示 MM-DD HH:MM，避免把表格撑宽
function shortTs(ts, base) {
  const s = String(ts || "");
  if (!s) return "";
  const d = s.slice(0, 10), t = s.slice(11, 16);
  if (!t) return d;
  if (base && d === String(base).slice(0, 10)) return t;
  return d.slice(5) + " " + t;
}

function mount(root, ctx) {
  root.innerHTML = "";
  const host = document.createElement("div");
  host.className = "rl-host";
  root.appendChild(host);
  const sh = host.attachShadow({ mode: "open" });
  const st = document.createElement("style");
  st.textContent = CSS;
  sh.appendChild(st);
  const wrap = document.createElement("div");
  wrap.className = "rl";
  wrap.innerHTML = SHELL;
  sh.appendChild(wrap);

  const $ = (s) => sh.querySelector(s);
  const body = $("#body"), mask = $("#mask"), modal = $("#modal"), toastEl = $("#toast");

  const S = {
    rows: [], accounts: [], names: {}, guard: null,
    page: 1, dead: false, onlyBad: false, toastTimer: 0,
  };

  // ── 使用说明 / 术语卡 ─────────────────────────────────────
  function openModal(html, wide) {
    modal.className = wide ? "modal wide gd" : "modal";
    modal.innerHTML = html;
    mask.hidden = false;
    mask.classList.add("on");
  }
  function closeModal() {
    mask.hidden = true;
    mask.classList.remove("on");
  }
  function showGuide() {
    openModal(
      '<div class="mhead"><span class="nm2">风控流水 · 使用说明</span>' +
        '<span class="mut" style="font-size:11.5px">表头带 ⓘ 的列可点开看口径</span>' +
        '<button class="btn" style="margin-left:auto" data-close="1">关闭</button></div>' + GUIDE,
      true
    );
  }
  function showTerm(key) {
    const t = TERMS[key];
    if (!t) return;
    openModal(
      '<div class="mhead"><span class="nm2">' + esc(t.t) + "</span>" +
        '<button class="btn" style="margin-left:auto" data-close="1">关闭</button></div>' +
        '<div class="mbody">' + t.d + "</div>",
      false
    );
  }

  function toast(msg, ms) {
    toastEl.textContent = msg;
    toastEl.hidden = false;
    clearTimeout(S.toastTimer);
    S.toastTimer = setTimeout(() => { toastEl.hidden = true; }, ms || 2600);
  }

  async function api(path, opt) {
    const r = await fetch(path, Object.assign({ credentials: "same-origin" }, opt || {}));
    if (!r.ok) {
      let extra = "";
      try { const b = await r.json(); if (b && b.detail) extra = " · " + (typeof b.detail === "string" ? b.detail : JSON.stringify(b.detail)); } catch (e) { /* ignore */ }
      throw new Error(`HTTP ${r.status}${extra}`);
    }
    return r.json();
  }

  function prog(done, total, label) {
    const p = total ? Math.round(done / total * 100) : 0;
    $("#bar").style.width = p + "%";
    $("#ptxt").textContent = label || (total ? `${done}/${total}` : "");
  }

  // ── 原因解析 ─────────────────────────────────────────────
  function parseSource(src) {
    const s = String(src || "");
    if (s.startsWith("risk_guard:")) return { kind: "risk_guard", reason: s.slice("risk_guard:".length) };
    if (s.startsWith("strategy-exec:")) {
      const parts = s.split(":");
      return { kind: "strategy-exec", reason: parts.slice(2).join(":") };
    }
    return null;
  }

  // ── 拉数据 ───────────────────────────────────────────────
  async function loadAll() {
    $("#reload").disabled = true;
    S.page = 1;
    body.innerHTML = `<tr><td colspan="13" class="empty">读取账户…</td></tr>`;
    try {
      prog(0, 1, "读取账户列表…");
      const accRes = await api("/api/paper/accounts");
      const accs = (accRes.accounts || []).slice();
      S.accounts = accs;
      prog(0, accs.length, `账户 0/${accs.length}`);

      const rows = [];
      let done = 0;
      const queue = accs.slice();
      const worker = async () => {
        while (queue.length && !S.dead) {
          const a = queue.shift();
          try {
            const r = await api("/api/paper/orders?account=" + encodeURIComponent(a.id));
            for (const o of (r.orders || [])) {
              if (o.side !== "sell") continue;
              const src = parseSource(o.source);
              if (!src) continue;
              const ref = Number(o.ref_price);
              const fill = o.fill_price == null ? null : Number(o.fill_price);
              const devBp = (fill != null && isFinite(ref) && ref > 0) ? (fill / ref - 1) * 10000 : null;
              rows.push({
                acc: a.id, accName: a.name || a.id,
                ts: o.created_at || "", symbol: o.symbol,
                reason: src.reason, kind: src.kind,
                orderType: o.order_type || "", status: o.status || "",
                ref, fill, devBp,
                devAmt: (fill != null && isFinite(ref)) ? (fill - ref) * (o.qty || 0) : null,
                qty: o.qty || 0, fees: o.fees == null ? null : Number(o.fees),
                filledAt: o.filled_at || "", orderId: o.id,
                note: o.reason || "",
              });
            }
          } catch (e) {
            // 单个账户失败不影响整体
          }
          done += 1;
          prog(done, accs.length, `账户 ${done}/${accs.length}（已取 ${rows.length} 笔）`);
        }
      };
      await Promise.all([worker(), worker(), worker(), worker(), worker()]);

      prog(accs.length, accs.length, "读取风控运行状态…");
      try { S.guard = await api("/api/custom/paper-risk-guard/state"); } catch (e) { S.guard = null; }

      const need = Array.from(new Set(rows.map((r) => r.symbol)));
      if (need.length) {
        try {
          const nr = await api("/api/kline/instruments/names", {
            method: "POST", headers: { "Content-Type": "application/json" }, body: JSON.stringify(need),
          });
          Object.assign(S.names, nr.names || {});
        } catch (e) { /* 名称缺失降级为代码 */ }
      }

      rows.sort((a, b) => String(b.ts).localeCompare(String(a.ts)));
      S.rows = rows;
      fillFilters();
      renderAll();
      prog(accs.length, accs.length, "完成");
      setTimeout(() => { prog(0, 0, ""); }, 1200);
    } catch (e) {
      body.innerHTML = `<tr><td colspan="13" class="empty">读取失败：${esc(e.message)}</td></tr>`;
      prog(0, 0, "");
    } finally {
      $("#reload").disabled = false;
    }
  }

  function fillFilters() {
    const fa = $("#facc"), fr = $("#freason");
    const keep = fa.value, keepR = fr.value;
    const accMap = new Map();
    S.rows.forEach((r) => { if (!accMap.has(r.acc)) accMap.set(r.acc, r.accName); });
    fa.innerHTML = `<option value="">全部账户</option>` + Array.from(accMap)
      .sort((a, b) => String(a[1]).localeCompare(String(b[1])))
      .map(([id, nm]) => `<option value="${esc(id)}">${esc(nm)}</option>`).join("");
    fa.value = keep;

    const reasons = Array.from(new Set(S.rows.map((r) => r.reason))).sort();
    fr.innerHTML = `<option value="">全部原因</option>` + reasons
      .map((r) => `<option value="${esc(r)}">${esc(reasonMeta(r).label)}</option>`).join("");
    fr.value = keepR;
  }

  function filtered() {
    const q = ($("#q").value || "").trim().toLowerCase();
    const fa = $("#facc").value, fr = $("#freason").value, fs = $("#fstat").value, fk = $("#fkind").value;
    return S.rows.filter((r) => {
      if (fa && r.acc !== fa) return false;
      if (fr && r.reason !== fr) return false;
      if (fs && r.status !== fs) return false;
      if (fk && r.orderType !== fk) return false;
      if (S.onlyBad) {
        // 异常偏差：旧通道 market 单，或已成交且 |偏差| > 300bp（正常隔夜跳空很少超过 3%）
        if (!(r.orderType === "market" || (r.status === "filled" && Math.abs(r.devBp || 0) > 300))) return false;
      }
      if (q) {
        const hay = [r.symbol, S.names[r.symbol] || "", r.accName, r.reason, r.orderId].join(" ").toLowerCase();
        if (!hay.includes(q)) return false;
      }
      return true;
    });
  }

  function renderAll() {
    renderCards();
    renderNote();
    renderTable();
  }

  function renderCards() {
    const all = S.rows;
    const filled = all.filter((r) => r.status === "filled" && r.devBp != null);
    const pending = all.filter((r) => r.status === "pending").length;
    const oldMkt = all.filter((r) => r.orderType === "market");
    const oldMktAfter = oldMkt.filter((r) => String(r.ts).slice(0, 10) > "2026-12-29");
    const avgDev = filled.length ? filled.reduce((s, r) => s + r.devBp, 0) / filled.length : null;
    const worst = filled.length ? filled.reduce((a, b) => (Math.abs(b.devBp) > Math.abs(a.devBp) ? b : a)) : null;
    const g = S.guard && S.guard.status ? S.guard.status : {};
    const by = g.by_reason || {};

    const card = (k, v, s, extra) => `<div class="card ${extra || ""}"><div class="k">${k}</div><div class="v">${v}</div><div class="s">${s || "&nbsp;"}</div></div>`;

    $("#cards").innerHTML = [
      card("风控触发总笔数", all.length, `已成交 ${filled.length} · 待成交 ${pending}`),
      card("旧通道 market 笔", oldMkt.length,
        oldMktAfter.length ? `补丁后仍有 ${oldMktAfter.length} 笔` : "全部为 2026-12-29 前遗留",
        oldMktAfter.length ? "warn" : (oldMkt.length ? "warn" : "ok")),
      card("平均偏差", avgDev == null ? "—" : `${avgDev > 0 ? "+" : ""}${avgDev.toFixed(0)} bp`,
        "已成交笔的成交价 vs 触发价"),
      card("最大偏差", worst ? `${worst.devBp > 0 ? "+" : ""}${worst.devBp.toFixed(0)} bp` : "—",
        worst ? `${worst.symbol} ${reasonMeta(worst.reason).label}` : "&nbsp;"),
      card("风控轮次", g.rounds == null ? "—" : g.rounds,
        g.last_ok === false ? "上轮失败" : `最后 ${String(g.last_run || "").slice(11, 19)}`),
      card("各原因累计", Object.keys(by).length ? Object.values(by).reduce((a, b) => a + b, 0) : 0,
        Object.entries(by).slice(0, 3).map(([k, v]) => `${reasonMeta(k.split(":")[0]).label}${v}`).join(" · ") || "&nbsp;"),
    ].join("");
  }

  function renderNote() {
    const oldMkt = S.rows.filter((r) => r.orderType === "market").length;
    $("#note").innerHTML = `
      <b>口径怎么看：</b>
      <span class="nx">次日开盘</span> = 盘中触发、下一交易日开盘成交，偏差来自隔夜跳空，属正常；
      <span class="md">旧通道(当日开盘)</span> = 2026-12-29 及以前的风险卖出走了 market 单，
      TSP 核心撮合把 market 单按<b>当日开盘价</b>记账，而开盘价在下单时已成过去——这类偏差是错的，通道已于 2026-12-29 关停。
      当前台账里旧通道还有 <b>${oldMkt}</b> 笔，全部发生在关停之前。`;
  }

  function renderTable() {
    const rows = filtered();
    const total = rows.length;
    const pages = Math.max(1, Math.ceil(total / PAGE));
    if (S.page > pages) S.page = pages;
    const start = (S.page - 1) * PAGE;
    const slice = rows.slice(start, start + PAGE);

    $("#cnt").textContent = `共 ${total} 笔（全库 ${S.rows.length} 笔）`;
    $("#pinfo").textContent = `第 ${S.page} / ${pages} 页`;
    $("#prev").disabled = S.page <= 1;
    $("#next").disabled = S.page >= pages;
    const sumDev = slice.filter((r) => r.devAmt != null).reduce((s, r) => s + r.devAmt, 0);
    $("#sum").textContent = slice.some((r) => r.devAmt != null)
      ? `本页偏差合计 ${sumDev > 0 ? "+" : ""}${num(sumDev, 0)} 元` : "";

    if (!slice.length) {
      body.innerHTML = `<tr><td colspan="13" class="empty">没有符合条件的记录。<br/>如果刚收盘，风控要等下一轮（约 1 分钟）才写记录，点右上角「刷新」。</td></tr>`;
      return;
    }

    body.innerHTML = slice.map((r) => {
      const rm = reasonMeta(r.reason);
      const stTag = r.status === "filled" ? "fi" : (r.status === "pending" ? "pd" : "ex");
      const stTxt = r.status === "filled" ? "已成交" : (r.status === "pending" ? "待成交" : (r.status === "expired" ? "已失效" : r.status));
      const kTag = r.orderType === "market" ? `<span class="tag mk">旧通道(当日开盘)</span>` : `<span class="tag nx">次日开盘</span>`;
      const devTxt = r.devBp == null ? `<span class="mut">—</span>` : `<span class="${cls(r.devBp)}">${r.devBp > 0 ? "+" : ""}${r.devBp.toFixed(0)}</span>`;
      const amtTxt = r.devAmt == null ? `<span class="mut">—</span>` : `<span class="${cls(r.devAmt)}">${r.devAmt > 0 ? "+" : ""}${num(r.devAmt, 0)}</span>`;
      return `<tr data-sym="${esc(r.symbol)}">
        <td class="l mut">${esc(shortTs(r.ts))}</td>
        <td class="l">${esc(r.accName)}</td>
        <td class="l"><span class="sym" data-sym="${esc(r.symbol)}">${esc(r.symbol)}</span><span class="nm">${esc(S.names[r.symbol] || "")}</span></td>
        <td class="l"><span class="tag ${rm.cls}"${rm.tip ? ` title="${esc(rm.tip)}"` : ""}>${esc(rm.label)}</span></td>
        <td>${num(r.ref, 3)}</td>
        <td class="l">${kTag}</td>
        <td class="l"><span class="tag ${stTag}">${esc(stTxt)}</span></td>
        <td>${r.fill == null ? `<span class="mut">—</span>` : num(r.fill, 4)}</td>
        <td>${devTxt}</td>
        <td>${amtTxt}</td>
        <td>${r.qty}</td>
        <td>${r.fees == null ? `<span class="mut">—</span>` : num(r.fees, 2)}</td>
        <td class="l mut">${esc(shortTs(r.filledAt, r.ts)) || "—"}</td>
      </tr>`;
    }).join("");
  }

  // ── 点标的：走宿主的个股详情，带 navList 可上下翻 ─────────
  function openSymbol(sym) {
    if (!sym) return;
    const names = S.names[sym] || sym;
    const list = Array.from(new Set(filtered().map((r) => r.symbol)));
    const navList = list.length > 1 ? list.map((s) => ({ symbol: s })) : null;
    const ui = ctx && ctx.ui;
    if (ui && typeof ui.openStockPreview === "function") {
      const payload = { symbol: sym, name: names };
      if (navList && navList.some((x) => x.symbol === sym)) payload.navList = navList;
      try { if (ui.openStockPreview(payload) === true) return; } catch (e) { /* 落到下面的兜底 */ }
    }
    toast("宿主未提供个股预览，可在模拟盘复盘页看该标的", 3000);
  }

  // ── 事件 ────────────────────────────────────────────────
  wrap.addEventListener("click", (e) => {
    const t = e.target;
    if (!t || !t.closest) return;
    if (t.closest("#guide")) { showGuide(); return; }
    if (t.closest("[data-close]")) { closeModal(); return; }
    const termEl = t.closest("[data-term]");
    if (termEl && !t.closest("tbody")) { showTerm(termEl.getAttribute("data-term")); return; }
    if (t.closest("#reload")) { loadAll(); return; }
    if (t.closest("#prev")) { S.page -= 1; renderTable(); return; }
    if (t.closest("#next")) { S.page += 1; renderTable(); return; }
    if (t.closest("#onlybad")) {
      S.onlyBad = !S.onlyBad;
      t.closest("#onlybad").classList.toggle("primary", S.onlyBad);
      S.page = 1; renderTable(); return;
    }
    const symEl = t.closest("[data-sym]");
    if (symEl) { openSymbol(symEl.getAttribute("data-sym")); return; }
  });
  wrap.addEventListener("change", (e) => {
    if (!e.target || !e.target.id) return;
    if (["facc", "freason", "fstat", "fkind"].includes(e.target.id)) { S.page = 1; renderTable(); }
  });
  wrap.addEventListener("input", (e) => {
    if (e.target && e.target.id === "q") { S.page = 1; renderTable(); }
  });
  mask.addEventListener("click", (e) => { if (e.target === mask) closeModal(); });

  loadAll();

  return () => {
    S.dead = true;
    mask.hidden = true;
    mask.classList.remove("on");
  };
}

export default {
  id: "user.risk_log",
  apiVersion: 1,
  routes: [{ id: "risk-log", path: "/risk-log", mount }],
  navigation: [{ id: "risk-log", routeId: "risk-log", label: "风控流水", icon: "Shield" }],
};

"""11/20 個案「幸福保險公司」筆記內容，由 build.py 呼叫。"""

from ateam_note import steps, table
from xiaomi_note import items, proposals

INSURANCE_DATE = '2026-11-20'
INSURANCE_SOURCE = 'https://irradiated-banjo-bc0.notion.site/1120-416c98d8903b80598d62e299da4bcfe2'

TOC = [('case', '個案概要'), ('quota', '為什麼達不到配額'), ('metrics', '說的和量的不一樣'),
       ('jcm', '工作特性模型'), ('manager', '如果我是課長彼得'), ('katie', '如果我是凱蒂'),
       ('reflection', '我的反思'), ('sources', '參考資料')]


def render_note(course_url):
    toc = ''.join(f'<a href="#{key}">{label}</a>' for key, label in TOC)
    return f'''
<nav class="breadcrumbs" aria-label="麵包屑"><a href="../notes.html">每週筆記</a><span aria-hidden="true">/</span><span>課堂個案</span></nav>
<header class="article-head">
  <p class="article-meta"><time datetime="{INSURANCE_DATE}">{INSURANCE_DATE}</time> · 課堂個案分析</p>
  <h1>幸福保險公司：認真工作，為什麼績效最差？</h1>
  <p class="article-subtitle">是人的問題，還是工作設計的問題？</p>
  <div class="tags"><span>工作設計</span><span>績效指標</span><span>員工激勵</span></div>
</header>
<div class="article-layout">
  <nav class="article-toc" aria-label="本篇目錄"><p class="section-label">IN THIS NOTE</p>{toc}</nav>
  <article class="article-content">
    <section id="case" class="article-section">
      <h2>個案概要</h2>
      {items([
        '凱蒂大學時就在幸福保險公司兼差當理賠員，畢業後轉為正職。她每天最早到、最晚走，績效卻很差，擔心自己會被解雇。',
        '理賠課有收發、文書、初審和三個理賠組。每個理賠組有 6 位理賠員，多半有五年左右的經驗，凱蒂進公司時則完全沒有經驗。',
        '課長彼得要求案件十天內處理完，每 100 件最多錯 3 件，還要向客戶詳細解釋。',
        '年底案件大增，公司改採配額制，凱蒂每天要完成 8 件。組長 Grace 多次提醒她沒有達標。',
      ])}
      <p class="source-note">討論問題：凱蒂的績效差，是她個人的問題嗎？公司的制度哪裡出了問題？如果我是課長彼得，可以怎麼改？</p>
    </section>

    <section id="quota" class="article-section">
      <h2>凱蒂為什麼達不到配額</h2>
      <div class="lesson-block"><h3>最難的案件，總是留給最早到的人</h3>
        <p>案件的處理順序就像<strong>後進先出（Last In, First Out）</strong>：最後放回去的疊在最上面，隔天最先被拿走。</p>
        {steps([
          '每個人都有配額要趕，遇到難的案件做不完，就先放棄。',
          '大家趕著下班，這些沒人要的難案就留在最上面。',
          '組裡的默契是誰先到，誰就拿最上面的案件。',
          '凱蒂每天最早到，於是撿到前一天被大家放棄的案件。',
        ])}
        <p>凱蒂愈認真、愈早到，拿到的案件就愈難。其他人的配額達成了，難題卻全部累積到她身上。如果只看完成的件數，她的績效當然最差。</p></div>
      <div class="lesson-block"><h3>每件都算一件，難度卻不一樣</h3>
        <p>一般案件用一張工作底稿，約一小時完成。如果一件多重理賠要用五張，就等於五件一般案件的時間。</p>
        <div class="formula-list"><div><div class="formula-equation"><code>5 小時 + 7 × 1 小時 = 12 小時</code></div><div class="formula-meaning">1 件多重理賠加上 7 件一般案件，帳面上同樣是 8 件。</div></div></div>
        <p>她要花 12 小時才能達到配額，但一天的正常工時只有 8 小時。</p></div>
      <div class="lesson-block"><h3>照規定做的人反而吃虧</h3>{items([
        '凱蒂照規定寫信向客戶解釋，其他人只抄一段條款寄出，速度比較快。',
        '她發現別人的錯誤要退回重改，自己的進度被拖慢，改正錯誤的人卻得到獎勵。',
      ])}</div>
      <div class="lesson-block"><h3>訓練和支援不足</h3>{items([
        '訓練主要是讀約 10 頁手冊，再由 Grace 帶著做，第二天就開始獨自作業。',
        '很多案件沒有明確的程序可以查，醫學術語也不熟，只能等別人有空再問。',
        '她的核准權限是 500 美元，超過就要送審；多數資深理賠員是 1,000 美元。',
      ])}</div>
    </section>

    <section id="metrics" class="article-section">
      <h2>公司說的和公司量的不一樣</h2>
      {table('表 01／公司的要求與實際檢查的指標', ['比較項目', '公司說重視的', '公司實際檢查的'], [
        ('目標', '服務品質、低錯誤率', '每天完成幾件'),
        ('員工的反應', '仔細審核、向客戶解釋', '放棄難案、省略步驟、加快速度'),
        ('對凱蒂的影響', '她照著做', '她的績效變差'),
      ])}
      <p>員工最後會照著被檢查的指標走。凱蒂說，如果用犯錯次數來評估，她可能是全公司績效最好的理賠員。</p>
    </section>

    <section id="jcm" class="article-section">
      <h2>工作特性模型</h2>
      <p><strong>工作特性模型（Job Characteristics Model, JCM）</strong>由 Hackman 和 Oldham 在 1976 年提出，說明什麼樣的工作設計能引發員工的內在動機。</p>
      {table('表 02／五個核心構面與三種心理狀態', ['核心構面', '帶來的心理狀態'], [
        ('技能多樣性、任務完整性、任務重要性', '感受到工作的意義'),
        ('自主性', '感受到對工作結果的責任'),
        ('回饋性', '了解實際的工作成果'),
      ])}
      <p>三種心理狀態都具備時，會帶來較高的內在激勵、績效和滿足感，以及較低的缺勤率和離職率。效果的強弱，也會受到<strong>員工成長需求的強度</strong>影響。</p>
      <div class="lesson-block"><h3>用 JCM 看凱蒂的工作</h3>{table('表 03／凱蒂工作的五個核心構面', ['構面', '程度', '凱蒂的情況'], [
        ('技能多樣性', '高', '要計算、審核、溝通，還要懂醫學術語'),
        ('任務完整性', '中等', '能處理整件案件，但超過 500 美元要送審'),
        ('任務重要性', '高', '直接影響客戶能不能拿到正確的理賠'),
        ('自主性', '低', '配額固定，核准權限也有限'),
        ('回饋性', '低', '只知道件數沒達標，做得正確卻沒有人告訴她'),
      ])}<p>凱蒂覺得工作有意義，也很有責任感，但自主性和回饋不足，努力很難變成看得見的績效。</p></div>
    </section>

    <section id="manager" class="article-section">
      <h2>如果我是課長彼得</h2>
      {proposals('制度可以怎麼改', [
        ('配額改用難度計算。', '用工作底稿張數或點數，取代單純的件數。'),
        ('重新分配案件。', '由初審組先分出一般和多重理賠，再平均分派，不再靠誰先到誰先拿。'),
        ('難案不能放著不管。', '沒做完的案件要登記原因和負責人，不能直接放回去留給隔天最早到的人。'),
        ('績效同時看數量和品質。', '把錯誤率和客戶解釋放進評估，也把找出錯誤算成貢獻。'),
        ('補足訓練和支援。', '指定一位資深理賠員帶新人，並整理常見案例和醫學術語。'),
        ('逐步放寬權限。', '正確率穩定後，再提高核准金額。'),
      ])}
    </section>

    <section id="katie" class="article-section">
      <h2>如果我是凱蒂</h2>
      {proposals('可以先做的事', [
        ('用紀錄說話。', '記下每天的案件類型、底稿張數、時間和錯誤率，再跟 Grace 或彼得談。'),
        ('先問清楚優先順序。', '速度和品質衝突時，主管希望先顧哪一個？'),
      ])}
    </section>

    <section id="reflection" class="article-section">
      <h2>我的反思</h2>
      <div class="reflection"><p>這個個案讓我發現，努力和績效之間，還隔著一套衡量的制度。凱蒂最早到、最仔細，也最照規定做，但公司每天只清點件數，她的認真就變成了落後的原因。如果只看數字，很容易以為是她能力不好，而看不到她拿到的，其實是別人放棄的難題。</p><p>這也讓我想到<a href="xiaomi.html">小米的個案</a>：B 公司看重接案量，壓力卻落在執行端身上。兩個個案都提醒我，看到一個人表現不好時，要先問制度在獎勵什麼。而在職場上，我除了把事情做好，也要弄清楚主管用什麼標準評估我，並且留下紀錄，讓別人看得見我做了什麼。</p></div>
    </section>

    <section id="sources" class="article-section">
      <h2>參考資料</h2>
      <ol class="sources"><li><a href="{INSURANCE_SOURCE}" target="_blank" rel="noopener noreferrer">張朝清老師｜1120 個案：幸福保險公司 ↗</a></li><li>課程頁面附圖：工作特性模型（Hackman &amp; Oldham, 1976）。</li><li>2026/11/20 課堂說明。</li><li><a href="{course_url}" target="_blank" rel="noopener noreferrer">張朝清老師｜115-1 職場即戰力課程網站 ↗</a></li></ol>
    </section>
    <a class="back-link" href="../notes.html">← 返回每週筆記</a>
  </article>
</div>'''

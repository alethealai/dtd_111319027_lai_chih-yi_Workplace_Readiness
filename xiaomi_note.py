"""11/13 個案「小米的職業生涯」筆記內容，由 build.py 呼叫。"""

XIAOMI_DATE = '2026-11-13'
XIAOMI_SOURCE = 'https://irradiated-banjo-bc0.notion.site/1113-416c98d8903b8021b6b2ca16525ed005'

TOC = [('case', '個案概要'), ('system', 'B 公司的兩套指標'), ('stuck', '為什麼很難離開'),
       ('advice', '如果我是 A 總'), ('info', '還需要哪些資訊'), ('options', '三條路的比較'),
       ('improve', '三家公司的制度改進'), ('reflection', '我的反思'), ('sources', '參考資料')]


def items(rows):
    return '<ul class="lesson-list">' + ''.join(f'<li>{row}</li>' for row in rows) + '</ul>'


def proposals(title, rows):
    lis = ''.join(f'<li><strong>{head}</strong><div class="proposal-detail">{detail}</div></li>' for head, detail in rows)
    return f'<div class="proposal-group"><h3>{title}</h3><ul class="proposal-list">{lis}</ul></div>'


OPTIONS = [
    ('薪資', 'B 加薪 15%，比 C 還高出數千元', '比現在的 B 高 10%', '個案沒有提到'),
    ('工作內容', '熟悉的專案組長工作，B 承諾增加人手', '客服部門的教育訓練講師，替供應商解決問題', '可能回到熟悉的調查業務，但當初想轉研究部門沒有成功'),
    ('對家庭', '環境熟悉，但壓力和工時可能沒有改變', '工作型態比較固定，福利制度完善', '要看能不能調到想做的職位'),
    ('要付出的代價', '如果制度沒變，壓力會回來，流動率高的問題也還在', '學習成本，要重新建立人脈和信任', '當初離開的原因還在不在'),
]


def options_table():
    head = '<tr><th scope="col">比較項目</th><th scope="col">留在 B</th><th scope="col">去 C</th><th scope="col">回 A</th></tr>'
    body = ''.join(f'<tr><th scope="row">{a}</th><td>{b}</td><td>{c}</td><td>{d}</td></tr>' for a, b, c, d in OPTIONS)
    return f'<div class="xm-table"><table><caption>表 01／留在 B、去 C、回 A 的比較</caption><thead>{head}</thead><tbody>{body}</tbody></table></div>'


def render_note(course_url):
    toc = ''.join(f'<a href="#{key}">{label}</a>' for key, label in TOC)
    return f'''
<nav class="breadcrumbs" aria-label="麵包屑"><a href="../notes.html">每週筆記</a><span aria-hidden="true">/</span><span>課堂個案</span></nav>
<header class="article-head">
  <p class="article-meta"><time datetime="{XIAOMI_DATE}">{XIAOMI_DATE}</time> · 課堂個案分析</p>
  <h1>小米的職業生涯</h1>
  <p class="article-subtitle">留下、離開，還是回去談？</p>
  <div class="tags"><span>職涯決策</span><span>組織制度</span><span>承諾升級</span></div>
  <p class="article-intro">從 A、B、C 三家公司的制度，看小米為什麼被困在現在的位置，並思考除了加薪、加人手以外，還有沒有別的路。</p>
</header>
<div class="article-layout">
  <nav class="article-toc" aria-label="本篇目錄"><p class="section-label">IN THIS NOTE</p>{toc}</nav>
  <article class="article-content">
    <section id="case" class="article-section">
      <h2>個案概要</h2>
      {items([
        '小米在 A 公司（選舉民調龍頭）從工讀的電話訪員做起，畢業後成為執行部門的主管助理。她想轉調研究部門沒有成功，後來離開 A 公司。',
        '她在 B 公司（客服外包的 call center，客戶有企業也有政府單位）當了四年專案組長，是現在最資深的一位，但工作壓力大，流動率也高。',
        '婚後有兩個孩子，她拿到 C 公司（外商在台灣新創的電商平台）的錄取，職位是客服部門的教育訓練講師，薪水比現在多 10%。',
        'B 公司為了慰留她，提出加薪 15%（比 C 還高），承諾增加人手，也提醒她孩子還小，留在熟悉的工作比較能兼顧家庭。',
      ])}
      <p class="source-note">討論問題：A 公司總經理應如何為小米分析並提供建議？小米還需要哪些資訊？A、B、C 三家公司的管理和制度可以怎麼改進？</p>
    </section>

    <section id="system" class="article-section">
      <h2>B 公司的兩套指標</h2>
      <div class="lesson-block"><h3>業務部與執行部</h3>{items([
        '<strong>業務部（Business）：</strong>績效看接案的數量與金額（P×Q），再加上高獎金，所以拚命接案。',
        '<strong>執行部（Execute）：</strong>專案分到 Prj1、Prj2、Prj3，小米負責其中一組，每組底下有 3～4 個小組，各自服務一家客戶。績效看的是如質、如期、如預算，也就是品質、成本與獲利。',
      ])}<p>兩邊的指標方向不一樣。業務只負責把案子接進來，接得愈多愈好；能不能做、賺不賺錢，全落到執行端身上。所以小米的壓力不只是個人問題，而是制度本身一直在製造壓力。</p></div>
      <div class="lesson-block"><h3>利潤公式</h3><div class="formula-list">
        <div><div class="formula-equation"><code>π = Revenue − Exp − Cost</code></div><div class="formula-meaning">利潤＝收益－費用－成本。</div></div>
        <div><div class="formula-equation"><code>π = P × Q − 人力費用</code></div><div class="formula-meaning">B 公司的收益來自接案價格乘以數量，主要成本是人力。</div></div>
      </div><p>同業競爭很激烈，價格壓不上去；人力一直流動，成本又持續增加。業務接得再多，利潤還是不高。</p></div>
      <div class="lesson-block"><h3>A 公司的制度</h3><p>A 公司採年功主義（Age-based、Job-Tenure），績效獎金依年資和職位決定。輪調（Rotation）和以多專案為基礎（Multi-Projects-Based）的工作方式，能提高員工的投入感（engage）。如果 A 當初有輪調的管道，小米可能不會因為轉調研究部被拒而離開。</p></div>
    </section>

    <section id="stuck" class="article-section">
      <h2>為什麼很難離開</h2>
      {items([
        '<strong>資產專屬性（Asset Specific）：</strong>她在 B 累積的能力和人脈，很多只在 B 有用。',
        '<strong>沉沒成本：</strong>已經投入四年，離開好像就浪費掉了。',
        '<strong>學習成本：</strong>去 C 要重新適應新環境和新工作。',
        '<strong>承諾升級（Escalating Commitment）：</strong>投入愈多，愈傾向繼續投入，即使原本的問題沒有解決。',
      ])}
      <p>B 的慰留（加薪 15%、加人手）剛好打在這幾點上。但小米真正的困擾是工作和家庭的衝突，加錢和加人手不一定能解決。</p>
    </section>

    <section id="advice" class="article-section">
      <h2>如果我是 A 總</h2>
      <p>A 總可以建議小米<strong>先回去跟 B 談談看</strong>，而且談的不只是加人、加錢，而是工作流程和制度本身。</p>
      {proposals('可以跟 B 談的內容', [
        ('業務單位是不是可以不要什麼案子都接？', '接案時設定金額的上限和下限，避免把「不會做、沒經驗、做不完、來不及完成」的案子直接丟給執行部。'),
        ('不只看接案數量。', '談判時把利潤、時間、品質、預算一起放進來討論。'),
        ('往專案經理的位置走。', '小米對 B 很重要，有談判的籌碼。她可以爭取當專案經理（Prj Mgr），有權挑案子，而不是被動接收分配下來的專案。'),
      ])}
      <p>所以這題不是只能在 B 和 C 之間二選一。先把留在 B 的條件談清楚，再跟 C 比較，決策的資訊才完整。</p>
    </section>

    <section id="info" class="article-section">
      <h2>還需要哪些資訊</h2>
      {proposals('要確認的事', [
        ('C 公司', '講師的工作量和工時、需不需要常出差、新創平台的營運穩不穩定、試用期怎麼算，以及之後的升遷路徑。'),
        ('B 公司', '「增加人手」是寫進合約的承諾，還是口頭說說？業務部的接案方式會不會跟著改？加薪之後，工作量會不會也增加？'),
        ('小米自己', '她最在意的是時間、壓力還是收入？家裡有沒有人能幫忙照顧孩子？她以後想往研究、管理還是教學發展？'),
      ])}
      <p>需要這些資訊，是因為 B 的慰留和 C 的條件都只談到薪水，但小米真正的問題是工作和家庭的衝突。要先確認哪一邊比較能解決這件事，比較才有意義。</p>
    </section>

    <section id="options" class="article-section">
      <h2>三條路的比較</h2>
      <p>除了留在 B 或去 C，如果 A 願意讓她回去，回 A 也是一個選項。</p>
      {options_table()}
    </section>

    <section id="improve" class="article-section">
      <h2>三家公司的制度改進</h2>
      {proposals('A 公司', [
        ('建立內部轉調的管道。', '讓想發展的員工有路可以走，像小米想從電訪轉到研究部門，就不必離開公司。'),
        ('績效獎金跟個人表現連動。', '現在獎金以公司整體績效為基礎，再依年資和職位決定，年功主義比較難留住表現好的年輕人。'),
      ])}
      {proposals('B 公司', [
        ('業務的績效改看專案獲利。', '不只看接案的數量和金額，讓業務部和執行部的指標方向一致。'),
        ('接案前先評估執行能力。', '設定接案金額的上下限，執行部要能參與接案判斷。'),
        ('降低組長的流動率。', '合理分配專案量，把資深組長的經驗變成新人訓練和交接制度。'),
      ])}
      {proposals('C 公司', [
        ('留住有經驗的人。', '完整的新人訓練，讓有經驗的人更快上手；提供彈性工時，讓員工能兼顧家庭。'),
      ])}
    </section>

    <section id="reflection" class="article-section">
      <h2>我的反思</h2>
      <div class="reflection"><p>這個個案讓我發現，一個人想不想離職，很多時候不只是看薪資待遇的個人選擇，而是公司制度的結果。像 A 公司的年功主義讓她轉不了部門，B 公司的業務指標讓執行端長期超載。而在面對慰留時，我學到需要多想一下：對方給的條件，是在解決我真正的問題，還是只是讓我更難離開？</p></div>
    </section>

    <section id="sources" class="article-section">
      <h2>參考資料</h2>
      <ol class="sources"><li><a href="{XIAOMI_SOURCE}" target="_blank" rel="noopener noreferrer">張朝清老師｜1113 個案：小米的職業生涯 ↗</a></li><li>2026/11/13 課堂白板筆記。</li><li><a href="{course_url}" target="_blank" rel="noopener noreferrer">張朝清老師｜115-1 職場即戰力課程網站 ↗</a></li></ol>
    </section>
    <a class="back-link" href="../notes.html">← 返回每週筆記</a>
  </article>
</div>'''

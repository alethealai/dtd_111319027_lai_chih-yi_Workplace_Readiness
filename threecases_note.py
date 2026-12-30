"""12/04 三個短個案（建築先鋒、門戶開放政策、雙子星大樓）筆記內容，由 build.py 呼叫。"""

from ateam_note import steps, table
from xiaomi_note import items, proposals

THREECASES_DATE = '2026-12-04'
THREECASES_SOURCE = 'https://irradiated-banjo-bc0.notion.site/1204-3fac98d8903b80779dbced7438e10fa5'

TOC = [('pioneer', '個案一：建築先鋒'), ('pioneer-ask', '如果我是蔣副總'), ('power', '權力與陰陽表裡'),
       ('open-door', '個案二：門戶開放政策'), ('before-after', '告狀之前與之後'), ('talk', '王主任怎麼對翁組長說'),
       ('fiedler', '領導權變模型'), ('successor', '建議與繼任人選'),
       ('towers', '個案三：雙子星大樓'), ('towers-judge', '反對、條件與管理'),
       ('reflection', '我的反思'), ('sources', '參考資料')]


def render_note(course_url):
    toc = ''.join(f'<a href="#{key}">{label}</a>' for key, label in TOC)
    return f'''
<nav class="breadcrumbs" aria-label="麵包屑"><a href="../notes.html">每週筆記</a><span aria-hidden="true">/</span><span>課堂個案</span></nav>
<header class="article-head">
  <p class="article-meta"><time datetime="{THREECASES_DATE}">{THREECASES_DATE}</time> · 課堂個案分析</p>
  <h1>三個短個案：建築先鋒、門戶開放、雙子星大樓</h1>
  <p class="article-subtitle">任命、授權與合作，決定之前要先看清楚什麼？</p>
  <div class="tags"><span>職場權力</span><span>領導權變</span><span>自製與外包</span></div>
</header>
<div class="article-layout">
  <nav class="article-toc" aria-label="本篇目錄"><p class="section-label">IN THIS NOTE</p>{toc}</nav>
  <article class="article-content">
    <section id="pioneer" class="article-section">
      <h2>個案一：建築先鋒</h2>
      <p>蔣副總剛帶團隊完成胡志明市的設廠專案回到台灣。隔天早上一進辦公室，就接到董事長特助來電，說高層期望他隔日飛往吉隆坡，負責另一項設廠計畫。</p>
      <div class="lesson-block"><h3>這項決策忽略了什麼</h3>{items([
        '<strong>是誰做的決定（Who?）：</strong>特助只說「高層期望」，沒有說是哪一位。特助可以傳話，但沒有職權指派副總，這麼重要的任命應該由高層直接談。',
        '<strong>為什麼是我（Why me?）：</strong>依工作需求資源模型（JD-R, Job Demands-Resources），工作需求增加，人力、時間和休息等資源也要跟上。兩個專案接在一起，沒有留下休養生息的時間。',
        '<strong>團隊怎麼辦：</strong>蔣副總也是 team leader，除了自己，還要幫部屬爭取休息。',
      ])}</div>
      <div class="lesson-block"><h3>成因與調整</h3><p>高層看到的是蔣副總有設廠經驗，急著啟動新專案，卻沒有考慮團隊的恢復時間，也沒有事先溝通。比較好的做法是由高層親自說明原因，先問過他的意願，再一起討論出發時間、人力和報酬，並在兩個專案之間固定安排休息。</p></div>
    </section>

    <section id="pioneer-ask" class="article-section">
      <h2>如果我是蔣副總</h2>
      <p>我不會馬上答應或拒絕，會先把這些事問清楚：</p>
      {steps([
        '<strong>是誰決定的？</strong>直接找那位高層談。',
        '<strong>為什麼是我？</strong>了解原因，也說明團隊需要休息。',
        '<strong>沒別人了嗎？</strong>確認公司有沒有其他人選。',
        '<strong>附近沒有其他可以支援的人了嗎？</strong>看看吉隆坡附近能不能先派人。',
        '<strong>那我自己先去，我的 member 後到，可以嗎？</strong>專案能先啟動，團隊也能休息。',
        '<strong>報酬怎麼算？</strong>談好津貼、獎金和補休。',
        '<strong>下不為例。</strong>這次可以配合，但不能變成慣例。',
      ])}
    </section>

    <section id="power" class="article-section">
      <h2>權力與陰陽表裡</h2>
      {items([
        '<strong>法統權：</strong>來自正式職位，也就是正式職權（Authority）。',
        '<strong>專家權：</strong>來自專業和經驗，例如蔣副總的設廠經驗，這也是他談條件的籌碼。',
        '<strong>參考權：</strong>來自別人的認同和信任，例如部屬願意跟著一位會替他們著想的主管。',
      ])}
      <p>特助雖然沒有指派副總的職權，卻離董事長很近，所以回應時還要有<strong>政治敏感度</strong>。直接拒絕可能得罪高層，全部答應又會犧牲自己和團隊。</p>
      <p>談的時候要兼顧<strong>陰陽表裡</strong>：表面上（陽）談的是公司和組織的需要，底下（陰）還有自己在意的報酬、休息和家庭。先從公司的需要說起，再帶到自己的條件，會比較容易談成。</p>
    </section>

    <section id="open-door" class="article-section">
      <h2>個案二：門戶開放政策</h2>
      <p>王組長相信開放溝通，同仁隨時可以約見他。升任主任後，他選了翁先生接任組長。</p>
      {items([
        '<strong>翁先生：</strong>年資久、做事穩當、執行力好，但個性保守、口才木訥，臨場反應較慢。',
        '<strong>周小姐：</strong>聰明、反應快、表達能力強，但比翁先生年輕六歲，做事偶有不周到，人際關係還在成長。',
      ])}
      <p>周小姐雖然失望，還是常往王主任辦公室跑，也會挑戰翁組長，並暗示自己的說法和王主任比較接近。某天放完假，翁組長去見王主任，說他做不下去了。</p>
      <p>原本的開放溝通，在王組長升任主任後變成了越級溝通。意見本來應該先經過翁組長這一層過濾（filter），再到王主任；周小姐直接找主任，組長的權力就被架空了。</p>
    </section>

    <section id="before-after" class="article-section">
      <h2>告狀之前與之後</h2>
      {table('表 01／告狀前後，王主任與翁組長各自的位置', ['', '事前（還沒告狀）', '事後（預期得到的結果）'], [
        ('翁組長', '心裡不爽，可以找周小姐、找王主任，或找其他組員談，但他一直不置可否', '提高自己的居中地位（Centrality），請王主任不要再對周小姐 Open，讓她的權力下降'),
        ('王主任', '早就知道有狀況，卻等著翁組長有一天來說「我不行了」', '讓翁組長知道是他擺平了人事問題，換來翁組長的效忠'),
      ]).replace('<th scope="col"></th>', '<td></td>')}
      <p>翁組長和周小姐都有求於王主任，王主任因此站在居中的位置，維持兩邊的<strong>權力平衡</strong>。但鎮壓周小姐也有風險，壓得太重，她可能會離職（Quit Job）。</p>
    </section>

    <section id="talk" class="article-section">
      <h2>王主任怎麼對翁組長說</h2>
      {steps([
        '「大哥，I know you as you know me，所以才會拜託您帶這個組。」',
        '「想當年我在組內的時候，if not you support me，很多事都推不動。」',
        '「難道你希望我換成她嗎？不會吧？」',
      ])}
      <p>先談交情和信任，再肯定他過去的支持，最後才點出換人的後果。這樣翁組長聽到的不是責備，而是自己被需要。</p>
    </section>

    <section id="fiedler" class="article-section">
      <h2>領導權變模型</h2>
      <div class="formula-list"><div><div class="formula-equation"><code>Leadership = f（Leader, Follower, Situation）</code></div><div class="formula-meaning">領導是領導者、部屬和情境的函數，要視情況而定。</div></div></div>
      <p>領導者關心的事可以分成兩種：<strong>關心生產</strong>（產出、任務、利潤）和<strong>關心員工</strong>（人和關係）。周小姐比較偏向前者。</p>
      <div class="lesson-block"><h3>費德勒（Fiedler）看的三個條件</h3>{items([
        '<strong>上司和下屬的關係：</strong>好或壞。',
        '<strong>主管的權力：</strong>高或低。',
        '<strong>工作任務的結構化程度（SOP）：</strong>強或弱。弱的時候，下屬無法獨立完成，需要上司幫忙。',
      ])}</div>
      {table('表 02／不同處境適合的領導方式', ['處境', '適合的方式', '原因'], [
        ('條件大多有利', '生產（任務）導向', '關係和權力都穩固，可以直接推進工作'),
        ('有好有壞', '員工（關係）導向', '需要先取得部屬的配合'),
        ('條件大多不利', '生產（任務）導向', '局面混亂，要先把任務和分工訂清楚'),
      ])}
      <p>翁組長和周小姐的關係不好，權力又被架空。如果組裡的工作已經有清楚的 SOP，他應該先經營關係；如果沒有，就要先把任務和分工訂清楚。</p>
      <div class="lesson-block"><h3>情境領導（Situational Leadership）</h3><p>這個模型看的是部屬的成熟度。從 M1 到 M4，部屬愈來愈成熟，主管的方式也跟著從告知、推銷、參與，走到授權。翁組長有執行力，但剛上任又被挑戰，信心不足，王主任還不能完全放手，要先給他支持。</p></div>
    </section>

    <section id="successor" class="article-section">
      <h2>建議與繼任人選</h2>
      {proposals('給王主任', [
        ('把門戶開放改成有層次的開放。', '組內的意見先回到翁組長，王主任不私下推翻他的決定。'),
        ('不要等到有人說做不下去。', '早就看出狀況，就應該早點介入，並向周小姐說明選翁先生的理由。'),
        ('給周小姐發揮的位置。', '例如負責需要創意的專案，讓她有成長的方向，也降低離職的可能。'),
      ])}
      {proposals('給翁組長', [
        ('就任時先談好分工。', '和王主任講清楚哪些事由組長決定，也主動找周小姐一對一談。'),
        ('發生狀況後不要悶著。', '不置可否會讓別人替自己定調，應該早點表達，並請王主任公開支持。'),
      ])}
      <p>如果我是王主任，我不會改變人選。現在換成周小姐，等於告訴大家越級溝通有用，而且她的人際處理還在成長，不一定帶得動資深同事。問題主要出在情境，先改善翁組長的處境，比換人更重要。</p>
    </section>

    <section id="towers" class="article-section">
      <h2>個案三：雙子星大樓</h2>
      <p>QQ 企業是南部的中型建設公司，這次進軍中部，推出兩棟 26 層、左右對稱的「雙子星大樓」。專案成員陳小姐建議，一棟自己承造（make），另一棟交給北部知名的建設公司營造。</p>
      <div class="lesson-block"><h3>陳小姐為什麼這樣建議</h3>{steps([
        '<strong>看別人有多強：</strong>兩棟大樓一樣，可以直接比較品質、時間、成本、數量、用料、耗時和人力，也能在旁邊偷看、偷學（Copycat）。',
        '<strong>針對性反擊：</strong>北部和南部的公司都可能進入中部市場，先摸清對手的實力，之後才知道怎麼應對。',
        '<strong>趕進度、加速度：</strong>兩棟同時施工，互相比較，進度會更快。',
        '<strong>練兵取糧：</strong>藉這個案子訓練自己的團隊，同時取得需要的資源。',
      ])}</div>
    </section>

    <section id="towers-judge" class="article-section">
      <h2>反對、條件與管理</h2>
      {proposals('可能的反對理由', [
        ('學習是雙向的。', '我們看得到對方，對方也看得到我們，還可能藉此在中部站穩腳步。'),
        ('品質可能不一致。', '兩棟外觀對稱，如果做工有落差，住戶會比較，也會影響品牌。'),
        ('成本和協調變複雜。', '分開發包會失去一起採購的規模，工地介面和責任也比較難釐清。'),
      ])}
      {proposals('比較可行的情況', [
        ('自己有能力蓋好其中一棟。', '兩邊實力差太多，比較的結果只會傷到自己。'),
        ('對方願意接受相同的規格和資訊揭露。', '沒有共同標準，就學不到東西，也無法比較。'),
        ('公司打算長期經營中部。', '這次學到的能力，要用得到下一個案子上，多花的成本才值得。'),
      ])}
      {proposals('要增加的管理做法', [
        ('統一規格和驗收標準。', '兩棟用同一套圖說、建材等級和檢驗方式。'),
        ('定期比較兩棟的進度、成本和品質。', '把差異記錄下來，才能把偷學變成自己的做法。'),
        ('設一個統籌的專案窗口。', '協調兩邊的工序、共用空間和安全責任。'),
        ('在合約裡寫清楚保密、保固和延誤責任。', '避免技術外流，也避免出問題時互相推卸。'),
      ])}
    </section>

    <section id="reflection" class="article-section">
      <h2>我的反思</h2>
      <div class="reflection"><p>這三個個案讓我發現，職場上的問題很少只有表面那一層。蔣副總接到的是一通電話，背後是誰有權力決定；翁組長說自己不夠資格，背後是權力被架空；陳小姐提議分開蓋，背後是想看清楚對手。</p><p>我也學到，遇到為難的事，不是只有答應或拒絕兩種選擇。先問清楚是誰決定的、為什麼、還有沒有別的辦法，再談自己的條件，會比忍著不說或直接放棄更好。</p></div>
    </section>

    <section id="sources" class="article-section">
      <h2>參考資料</h2>
      <ol class="sources"><li><a href="{THREECASES_SOURCE}" target="_blank" rel="noopener noreferrer">張朝清老師｜1204 個案：考古題 ↗</a></li><li>2026/12/04 課堂白板筆記。</li><li>Planio〈Fiedler's Contingency Theory of Leadership〉圖表。</li><li>LogRocket〈Situational leadership: Influence behaviors〉圖表。</li><li><a href="{course_url}" target="_blank" rel="noopener noreferrer">張朝清老師｜115-1 職場即戰力課程網站 ↗</a></li></ol>
    </section>
    <a class="back-link" href="../notes.html">← 返回每週筆記</a>
  </article>
</div>'''

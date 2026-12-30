"""11/27 個案「班德墊子公司」筆記內容，由 build.py 呼叫。"""

from ateam_note import table
from xiaomi_note import items, proposals

BANDER_DATE = '2026-11-27'
BANDER_SOURCE = 'https://irradiated-banjo-bc0.notion.site/1127-416c98d8903b80588dd0f4623d8c250d'

TOC = [('case', '個案概要'), ('sales', '為什麼從銷售量著手'), ('budget', '廣告費花在哪裡'),
       ('survey', '調查資料告訴我們什麼'), ('mix', '該改變推廣組合嗎'),
       ('reflection', '我的反思'), ('sources', '參考資料')]


def render_note(course_url):
    toc = ''.join(f'<a href="#{key}">{label}</a>' for key, label in TOC)
    return f'''
<nav class="breadcrumbs" aria-label="麵包屑"><a href="../notes.html">每週筆記</a><span aria-hidden="true">/</span><span>課堂個案</span></nav>
<header class="article-head">
  <p class="article-meta"><time datetime="{BANDER_DATE}">{BANDER_DATE}</time> · 課堂個案分析</p>
  <h1>班德墊子公司：想多賣床墊，該改廣告還是改現場？</h1>
  <p class="article-subtitle">從「知道品牌」到「真的購買」，中間發生了什麼？</p>
  <div class="tags"><span>推廣組合</span><span>消費者行為</span><span>市場調查</span></div>
</header>
<div class="article-layout">
  <nav class="article-toc" aria-label="本篇目錄"><p class="section-label">IN THIS NOTE</p>{toc}</nav>
  <article class="article-content">
    <section id="case" class="article-section">
      <h2>個案概要</h2>
      {items([
        '班德公司位於洛杉磯，生產椅墊、床墊、彈簧和沙發床，賣得最多的是「舒適牌」的墊子和彈簧床。',
        '舒適牌每年的廣告費是 40 萬美元，同樣的媒體組合已經用了三年。',
        '對手德美牌的廣告費和媒體運用，估計與舒適牌差不多。良宵牌則集中在與家具店合作的報紙廣告。',
        '公司花 5,000 美元做市場調查，抽選 6,000 戶，回收 999 份，回收率約 17%。',
      ])}
      <p class="source-note">討論問題：從調查資料來看，哪些因素影響了消費者購買墊子？班德公司應該改變推廣組合嗎？</p>
    </section>

    <section id="sales" class="article-section">
      <h2>為什麼只能從銷售量著手</h2>
      <p>利潤受價格、成本和銷售量影響。這個行業競爭激烈，價格大致固定，成本也很難再降，產品接近<strong>大宗物資化（commodity）</strong>。想增加利潤，就要靠行銷提高銷售量。</p>
      <div class="lesson-block"><h3>行銷 4P</h3>{items([
        '<strong>Price</strong>：定價',
        '<strong>Product</strong>：產品',
        '<strong>Place</strong>：通路（Distribution Channel）',
        '<strong>Promotion</strong>：促銷',
      ])}</div>
      <div class="lesson-block"><h3>促銷工具會隨時間改變</h3>{table('表 01／不同階段的促銷工具', ['階段', '主要工具'], [
        ('剛起步', '人員銷售'),
        ('快速成長', '廣告'),
        ('高峰、趨於平緩', '銷售促銷、搭配銷售（bundling）'),
        ('開始下滑', '直銷、直效行銷'),
      ])}</div>
    </section>

    <section id="budget" class="article-section">
      <h2>廣告費花在哪裡</h2>
      {table('表 02／舒適牌每年 40 萬美元廣告費的分配', ['媒體', '比例', '金額'], [
        ('電視：週二、四、日晚間 11 點新聞的氣象報告', '60%', '24 萬美元'),
        ('報紙：與家具店的合作廣告', '24%', '9.6 萬美元'),
        ('賣場展示（POP）', '16%', '6.4 萬美元'),
      ])}
      <p>晚上 11 點是睡前時間，觀眾正好在家，和床墊的使用情境相符。</p>
    </section>

    <section id="survey" class="article-section">
      <h2>調查資料告訴我們什麼</h2>
      <div class="lesson-block"><h3>誰決定品牌</h3>{table('表 03／由誰決定購買的品牌', ['決定者', '比例'], [
        ('夫妻一起', '46%'),
        ('妻子', '27%'),
        ('丈夫', '9%'),
        ('不記得、沒有回答', '18%'),
      ])}<p>妻子參與的決定合計有 73%，所以廣告訴求要重視女性。不同對象適合不同的廣告：</p>{items([
        '<strong>女性</strong>：電視廣告，用代言人加深記憶。',
        '<strong>男性</strong>：功能性廣告，直接說明地點、特賣會、折扣和截止日期。',
      ])}</div>
      <div class="lesson-block"><h3>知道品牌，不等於想買</h3>{table('表 04／品牌認知、偏好與廣告記憶', ['品牌', '知道這個品牌', '購買前就偏好', '記得電視廣告', '記得報紙廣告'], [
        ('舒適牌', '88%', '7%', '26%', '6%'),
        ('德美牌', '87%', '6%', '31%', '4%'),
        ('良宵牌', '90%', '10%', '4%', '6%'),
      ])}{items([
        '舒適牌的電視廣告有被記住，知名度也很高，但購買前就偏好它的人只有 7%。',
        '良宵牌幾乎沒有人記得它的電視廣告，偏好度卻最高。',
        '<strong>65% 的人購買前沒有特定偏好</strong>，他們的選擇還有機會被影響。',
      ])}<p>床的使用年限很長，消費者很久才買一次。品牌排名來自長期累積的刻板印象，和廣告沒有關係。</p></div>
      <div class="lesson-block"><h3>到了現場，有人會變心</h3><p>用貝氏統計的條件機率 <strong>P（事後｜事前）</strong>來看，已知購買前偏好舒適牌，最後真的買舒適牌的機率是 77%。</p>{table('表 05／原本偏好的品牌，最後真的買了嗎', ['原本偏好', '最後買了同一品牌'], [
        ('舒適牌', '77%'),
        ('貝貝牌', '82%'),
        ('德美牌', '83%'),
        ('良宵牌', '82%'),
        ('加里福尼亞牌', '82%'),
      ])}<p>舒適牌是五個品牌中最低的，原本偏好它的人有 12% 改買良宵牌。</p></div>
      <div class="lesson-block"><h3>消費者會逛，也會一起買</h3>{items([
        '57% 的人會比較一家以上的店。',
        '消費者可能先逛百貨公司（Department Store）看價格，再到賣場試躺，也可能改在網路上買。',
        '67% 的人買墊子時，會一起買臥房組、彈簧床或彈簧墊，適合做產品組合和搭配銷售。',
        '主要購買地點是家具行（36%）和百貨公司（31%）。',
      ])}</div>
      <div class="lesson-block"><h3>什麼會影響選擇</h3>{table('表 06／選擇品牌的因素（「很重要」與「重要」合計）', ['因素', '舒適牌購買者', '所有品牌'], [
        ('以前使用經驗', '49%', '41%'),
        ('店員的建議', '46%', '41%'),
        ('廣告', '46%', '31%'),
        ('特別折扣', '37%', '30%'),
        ('拍賣廣告', '22%', '27%'),
      ])}<p>選擇家具行時，最重要的是店的聲譽（73%），其次是特價（48%），家具行廣告只有 24%。</p></div>
    </section>

    <section id="mix" class="article-section">
      <h2>該改變推廣組合嗎</h2>
      <div class="lesson-block"><h3>銷售量增加，是因為多做報紙廣告嗎？</h3><p>良宵牌以報紙廣告為主，偏好度也最高，但記得它報紙廣告的人只有 6%，和舒適牌一樣。只靠這份資料，不能證明把電視預算移到報紙，銷售量就會增加。</p></div>
      <div class="lesson-block"><h3>與其改變廣告，不如調整現場</h3><p>廣告讓人想去逛，現場則可能讓人變心。</p>{table('表 07／用正反合思考怎麼提高銷售量', ['正', '反', '合'], [
        ('降價可以增加銷售量', '價格大致固定，很難再降', '改用廣告'),
        ('增加廣告可以提高銷售量', '知名度已經很高，偏好度仍低', '建立品牌，並改善現場'),
        ('靠現場銷售人員促銷', '消費者也可能想自己比較', '用大賣場和動線設計，讓顧客自行選購'),
      ])}</div>
      {proposals('可以怎麼做', [
        ('加強人員銷售。', '找出頂尖銷售員的做法，教給其他店員，再用獎金提高銷售動機。'),
        ('規劃賣場動線（Layout Design）。', '參考對手的陳列，讓顧客容易找到、試躺和比較。'),
        ('推出搭配組合。', '把床墊、彈簧床和臥房組放在一起銷售。'),
        ('考慮大賣場。', '空間夠大，顧客就能自行選購，不必完全依賴銷售人員。'),
        ('保留電視廣告，但調整內容。', '廣告負責讓人記得品牌，再把人帶到現場。'),
        ('先小規模測試。', '選幾家店調整現場，和沒有調整的店比較銷售量，再決定要不要移動預算。'),
      ])}
    </section>

    <section id="reflection" class="article-section">
      <h2>我的反思</h2>
      <div class="reflection"><p>這個個案讓我發現，知名度高不代表賣得好。舒適牌有 88% 的人知道，購買前就偏好它的人卻只有 7%。如果只看知名度，會以為廣告很成功；如果只看銷售量，又可能急著換媒體。把資料放在一起看，才會注意到從「知道」到「購買」之間，還有逛街、比較和店員建議這幾步。</p><p>這也提醒我，看到問題時不要只在原本的選項裡找答案。公司問的是廣告該放電視還是報紙，但真正值得改的可能是賣場。</p></div>
    </section>

    <section id="sources" class="article-section">
      <h2>參考資料</h2>
      <ol class="sources"><li><a href="{BANDER_SOURCE}" target="_blank" rel="noopener noreferrer">張朝清老師｜1127 個案：班德墊子公司 ↗</a></li><li>2026/11/27 課堂白板筆記。</li><li><a href="{course_url}" target="_blank" rel="noopener noreferrer">張朝清老師｜115-1 職場即戰力課程網站 ↗</a></li></ol>
    </section>
    <a class="back-link" href="../notes.html">← 返回每週筆記</a>
  </article>
</div>'''

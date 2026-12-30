"""10/30 個案「魚與熊掌之爭」與 CleanStart 經營模擬筆記內容，由 build.py 呼叫。"""

from ateam_note import table
from xiaomi_note import items, proposals

CLEANSTART_DATE = '2026-10-30'
CLEANSTART_SOURCE = 'https://irradiated-banjo-bc0.notion.site/1030-CleanStart-Tech-3fac98d8903b80d5aa0cfcb7759b8d4c'
CLEANSTART_GAME = 'https://changchaoching.github.io/Simulate-CleanStart-Clean-Energy-Startup/'

TOC = [('case', '個案概要'), ('sides', '兩邊都有道理'), ('archetypes', '用系統基模看問題'),
       ('experts', '四位專家怎麼說'), ('bob', '如果我是鮑伯'), ('simulation', 'CleanStart 模擬'),
       ('expansion', '如果把錢拿去擴產'), ('reflection', '我的反思'), ('sources', '參考資料')]


def render_note(course_url):
    toc = ''.join(f'<a href="#{key}">{label}</a>' for key, label in TOC)
    return f'''
<nav class="breadcrumbs" aria-label="麵包屑"><a href="../notes.html">每週筆記</a><span aria-hidden="true">/</span><span>課堂個案</span></nav>
<header class="article-head">
  <p class="article-meta"><time datetime="{CLEANSTART_DATE}">{CLEANSTART_DATE}</time> · 課堂個案與經營模擬</p>
  <h1>魚與熊掌之爭：研發和行銷，該先投哪一個？</h1>
  <p class="article-subtitle">從威士忌酒廠的個案，到 24 季的新創經營模擬</p>
  <div class="tags"><span>資源分配</span><span>系統基模</span><span>經營模擬</span></div>
</header>
<div class="article-layout">
  <nav class="article-toc" aria-label="本篇目錄"><p class="section-label">IN THIS NOTE</p>{toc}</nav>
  <article class="article-content">
    <section id="case" class="article-section">
      <h2>個案概要</h2>
      {items([
        '葛倫米迪是老牌蘇格蘭威士忌酒廠，年營業額約一億美元。新總裁鮑伯上任三個月，就要向董事會說明行銷費用為什麼暴增。',
        '行銷部要在 25 座城市各辦 4 場品酒會，約花 150 萬美元，還有新網站、客服中心和生日優惠。',
        '營業額強勁成長，但行銷費用超過獲利的一半，研發支出也被縮減。',
      ])}
      <p class="source-note">討論問題：產品和行銷，葛倫米迪的創新應該以哪一個為優先？</p>
    </section>

    <section id="sides" class="article-section">
      <h2>兩邊都有道理</h2>
      {table('表 01／行銷長與首席製酒師的立場', ['比較項目', '行銷長奈文', '首席製酒師艾利斯'], [
        ('相信什麼', '產品容易被模仿，顧客關係才是優勢', '顧客要的就是頂級威士忌'),
        ('想做什麼', '品酒會、網站、客服', '量產單桶裝瓶酒'),
        ('盲點', '顧客多喝，可能只是因為免費', '酒再好，也要有人知道'),
      ])}
    </section>

    <section id="archetypes" class="article-section">
      <h2>用系統基模看問題</h2>
      {items([
        '<strong>捨本逐末：</strong>用促銷換銷量，見效快，卻擠壓了研發這個根本解。',
        '<strong>成長與投資不足：</strong>需求被拉高，但陳年酒要 6 到 25 年以上才能上市，產能追不上。',
      ])}
      <details class="swot-supplement"><summary>點我看 10/30 課堂白板原版筆記照片（2 張）</summary>
        <figure class="class-photo"><img src="../assets/cleanstart/whiteboard-1030-1-causal-loop.jpg" alt="10/30 課堂白板：研發與行銷的因果環圖" width="1500" height="2000" loading="lazy"><figcaption>10/30 課堂白板（一）</figcaption></figure>
        <figure class="class-photo"><img src="../assets/cleanstart/whiteboard-1030-2-promotion.jpg" alt="10/30 課堂白板：行銷促銷工具與成長曲線" width="1500" height="2000" loading="lazy"><figcaption>10/30 課堂白板（二）</figcaption></figure>
      </details>
    </section>

    <section id="experts" class="article-section">
      <h2>四位專家怎麼說</h2>
      {table('表 02／專家的診斷與建議', ['專家', '看法'], [
        ('哈特曼總裁<br>赫曼', '兩邊要平衡；25 座城市太分散，單桶酒可以跟高級通路合作'),
        ('市場空間公司<br>雷波特', '行銷有效，真正的問題在組織；單桶酒本身就是行銷'),
        ('威夫公司<br>達爾', '這套做法適合伏特加；威士忌該善用稀有性，找對人試飲'),
        ('唐肯品牌<br>史卡菲多', '把研發和業務放進同一個組織，從一開始就合作'),
      ])}
    </section>

    <section id="bob" class="article-section">
      <h2>如果我是鮑伯</h2>
      {proposals('三個決定', [
        ('先批准單桶裝瓶酒的小規模計畫。', '桶號和日期印在酒標上，讓工藝變成行銷。'),
        ('品酒會縮到有效的城市。', '追蹤停掉免費試飲後的回購率。'),
        ('研發和行銷共同提案、共用指標。', '不再各自搶預算。'),
      ])}
    </section>

    <section id="simulation" class="article-section">
      <h2>CleanStart 模擬：把取捨放進 24 季</h2>
      <p>我原本想先打響知名度，再投入研發。和 AI 討論後，我把補工程師的時間提早到第 3 季，再由 AI 依這個策略操作完 24 季。</p>
      {table('表 03／緩速擴張的經營結果', ['季末', '工程師／業務', '接單', '品質', '當季淨利'], [
        ('第 4 季', '17／10', '205', '1.73x', '$0.26M'),
        ('第 8 季', '39／15', '442', '2.28x', '$1.32M'),
        ('第 16 季', '42／15', '708', '2.75x', '$3.20M'),
        ('第 24 季', '42／15', '1,043', '2.97x', '$5.08M'),
      ])}
      <p>第 18 季上市，最終估值 $228.6M，我持股 39.5%，約值 $90.4M。</p>
      <figure class="class-photo"><img src="../assets/cleanstart/simulator-result-q24.jpg" width="1036" height="1062" loading="lazy" alt="CleanStart 模擬器第 24 季結果：估值 228.6M、持股 39.5%、累計淨利 57,383,604"><figcaption>緩速擴張跑完 24 季的模擬器畫面。</figcaption></figure>
      <div class="lesson-block"><h3>怎麼了？</h3><p>前兩季虧損，第 3 季轉盈。知名度第 5 季就到 95% 上限，之後的成長主要來自品質、市場擴大和交貨能力。</p></div>
      <div class="lesson-block"><h3>怎麼辦？</h3><p>業務停在 15 人，資源轉向工程師。需求超過產能時，用漲價和增聘來平衡，欠單最多只有 10 套。</p></div>
      <div class="lesson-block"><h3>還有嗎？</h3><p>有，現金幾乎沒用到。四輪共募 $24.25M，最後手上卻有 $81.8M。種子輪可以當作保險，但 A 輪之後公司已經開始賺錢，後面的募資主要是為了取得上市資格，代價是持股從 90.9% 降到 39.5%。</p></div>
    </section>

    <section id="expansion" class="article-section">
      <h2>問 AI：如果把錢拿去擴產呢？</h2>
      <p>既然現金用不完，我想知道拿到 A、B 輪之後全力擴產會不會更好。前 6 季維持不變，第 7 季起每季都招滿 8 位工程師，同樣由 AI 操作。</p>
      {table('表 04／第 24 季的三種結果', ['比較項目', '緩速擴張', '擴產，價格相同', '擴產＋降價'], [
        ('工程師', '42 人', '136 人', '136 人'),
        ('單價', '$8,300', '$8,300', '$5,100'),
        ('當季交付', '1,046 套', '1,181 套', '2,223 套'),
        ('產能使用率', '約 99%', '約 62%', '約 100%'),
        ('累計淨利', '<strong>$57.4M</strong>', '$40.6M', '$40.4M'),
        ('剩餘現金', '$81.8M', '$64.5M', '$64.4M'),
        ('公司估值', '$228.6M', '$233.9M', '<strong>$252.5M</strong>'),
      ])}
      {items([
        '<strong>瓶頸在需求，不在錢。</strong>價格不變時，工程師增加到 3 倍以上，交付只多 13%。',
        '<strong>估值高不代表賺得多。</strong>降價衝量讓估值最高，累計淨利卻少了約三成，和葛倫米迪銷售成長、獲利變差的情況很像。',
        '<strong>擴張要看訂單，不是看現金。</strong>有錢可以擴產，不代表市場需要那麼多產能。',
      ])}
    </section>

    <section id="reflection" class="article-section">
      <h2>我的反思</h2>
      <div class="reflection"><p>一開始我把行銷和研發當成先後順序，跑完才發現它們互相咬合：沒有行銷，好產品沒人知道；研發跟不上，訂單也交不出來。葛倫米迪的困難不只是預算怎麼分，而是兩個部門都只看見自己的那一半。</p><p>擴產的對照也改變了我對資金的看法。我原本覺得錢放著不用很浪費，應該全部拿去擴大生產，結果人多了，訂單卻沒有跟著增加。以後遇到資源分配的問題，必須先審慎評估投入資源的效益多高，再決定到底要不要投入。不是每次投入都能夠有相應的回饋，就像刷卡的回饋，它是有門檻限制的，超過一定的投入，投資報酬率可能會降低。</p></div>
    </section>

    <section id="sources" class="article-section">
      <h2>參考資料</h2>
      <ol class="sources"><li><a href="{CLEANSTART_SOURCE}" target="_blank" rel="noopener noreferrer">張朝清老師｜1030 CleanStart Tech ↗</a></li><li>Nunes, P. F., &amp; Driggs, W. W.〈魚與熊掌之爭：當研發槓上行銷〉（What Serves the Customer Best?），《哈佛商業評論》全球中文版，2006 年 10 月，含四篇專家評論。</li><li>課程簡報〈魚與熊掌之爭：當研發槓上行銷〉。</li><li><a href="{CLEANSTART_GAME}" target="_blank" rel="noopener noreferrer">CleanStart：清潔科技新創經營模擬器 ↗</a></li><li><a href="{course_url}" target="_blank" rel="noopener noreferrer">張朝清老師｜115-1 職場即戰力課程網站 ↗</a></li></ol>
    </section>
    <a class="back-link" href="../notes.html">← 返回每週筆記</a>
  </article>
</div>'''

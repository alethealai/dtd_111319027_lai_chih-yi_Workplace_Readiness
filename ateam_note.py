"""12/11 個案「A-Team」筆記內容，由 build.py 呼叫。"""

from xiaomi_note import items, proposals

ATEAM_DATE = '2026-12-11'
ATEAM_SOURCE = 'https://irradiated-banjo-bc0.notion.site/12-11-A-Team-431c98d8903b8016b9f9eff9044fa35f'

TOC = [('case', '個案概要'), ('fdi', '企業為什麼要去海外'), ('stay', '外移，還是根留台灣'),
       ('upgrade', '不如力求上進'), ('operate', 'A-Team 怎麼運作'), ('red-queen', '紅皇后效應'),
       ('results', 'A-Team 的成果'), ('next', '如果我是羅祥安'), ('fifty', '延伸：產業的五十年'),
       ('reflection', '我的反思'), ('sources', '參考資料')]


def steps(rows):
    return '<ol class="lesson-list">' + ''.join(f'<li>{row}</li>' for row in rows) + '</ol>'


def table(caption, head, rows):
    ths = ''.join(f'<th scope="col">{cell}</th>' for cell in head)
    body = ''.join(f'<tr><th scope="row">{row[0]}</th>' + ''.join(f'<td>{cell}</td>' for cell in row[1:]) + '</tr>' for row in rows)
    return f'<div class="xm-table"><table><caption>{caption}</caption><thead><tr>{ths}</tr></thead><tbody>{body}</tbody></table></div>'


def render_note(course_url):
    toc = ''.join(f'<a href="#{key}">{label}</a>' for key, label in TOC)
    return f'''
<nav class="breadcrumbs" aria-label="麵包屑"><a href="../notes.html">每週筆記</a><span aria-hidden="true">/</span><span>課堂個案</span></nav>
<header class="article-head">
  <p class="article-meta"><time datetime="{ATEAM_DATE}">{ATEAM_DATE}</time> · 課堂個案分析</p>
  <h1>A-Team：巨大與美利達的競合</h1>
  <p class="article-subtitle">產業不外移，對手為什麼願意一起升級？</p>
  <div class="tags"><span>國際化策略</span><span>產業升級</span><span>競合關係</span></div>
</header>
<div class="article-layout">
  <nav class="article-toc" aria-label="本篇目錄"><p class="section-label">IN THIS NOTE</p>{toc}</nav>
  <article class="article-content">
    <section id="case" class="article-section">
      <h2>個案概要</h2>
      {items([
        '台灣自行車年產量在 1980 年代曾超過一千萬輛，以代工（OEM）為主。1990 年代起，大陸以廉價勞力吸引台商設廠，台灣出口量到 2002 年只剩約 422 萬輛。',
        '網球拍、傘和運動鞋都已失去世界領先地位，自行車業擔心自己是下一個。',
        '2003 年 1 月 1 日，巨大（Giant）和美利達（Merida）這兩個最大的競爭對手，聯合 11 家供應商成立 A-Team，2006 年增加到 21 家。',
        'A-Team 引進豐田式生產，目標是高品質、高價值的創新車款，和大陸的低價車區隔開來。',
      ])}
      <p class="source-note">討論問題：產業一定要外移嗎？Toyota 為什麼願意教？競爭對手為什麼願意互相開放工廠？誰是最大受益人？</p>
    </section>

    <section id="fdi" class="article-section">
      <h2>企業為什麼要去海外</h2>
      <p><strong>海外直接投資（FDI, Foreign Direct Investment）</strong>：企業從母國（Home Country）進入地主國（Host Country）投資，例如台灣到中國大陸。選擇目標市場時，要先想清楚動機。</p>
      <div class="lesson-block"><h3>五種動機</h3>{steps([
        '<strong>成本（Cost Seeking）：</strong>降低生產成本。',
        '<strong>效率（Efficiency Seeking）：</strong>提高營運效率。',
        '<strong>資源（Resource Seeking）：</strong>取得當地資源。',
        '<strong>勞力（Labor Seeking）：</strong>從資源再延伸出來，尋找勞動力。',
        '<strong>市場（Market Seeking）：</strong>看重當地人口和市場。',
      ])}</div>
      <div class="lesson-block"><h3>四種國際化策略</h3>{table('表 01／四種國際化策略', ['降低成本、標準化', '因地制宜程度低', '因地制宜程度高'], [
        ('程度高', '<strong>全球化</strong> Globalization：全球統一 SOP', '<strong>跨國策略</strong> Transnational：兼顧標準化與當地需求'),
        ('程度低', '<strong>國際化</strong> Internationalization：以進出口貿易為主', '<strong>多國策略</strong> Multi-domestic：依當地行情做差異化'),
      ])}</div>
    </section>

    <section id="stay" class="article-section">
      <h2>產業外移，還是根留台灣</h2>
      {items([
        '<strong>區位優勢（LSA, Location Specific Advantage）：</strong>這個地方才有的條件。',
        '<strong>全球競爭優勢（GCA, Global Competitive Advantage）：</strong>放到全球市場也有競爭力。',
      ])}
      {table('表 02／全球競爭優勢與區位優勢', ['', 'LSA 高', 'LSA 低'], [
        ('GCA 高', '留在當地發展，例如半導體、NB／PC', '球拍、鞋、傘、紡織：退出（Quit），或轉進另一個國家'),
        ('GCA 低', '衰退、退出', '衰退、退出'),
      ]).replace('<th scope="col"></th>', '<td></td>')}
      <p>產業移到另一個國家後，會在那裡重新找到「雙高」的位置。等當地優勢消失，又得再搬一次。所以外移解決的是眼前的成本，不一定能留住優勢。</p>
      <p>自行車業當時也站在這個路口。它由巨大和美利達雙頭寡占，背後各有供應商，兩家一走，整條供應鏈都會受影響。這時需要政府出面，把研發（R&amp;D）和人才留在台灣。</p>
    </section>

    <section id="upgrade" class="article-section">
      <h2>東進、西進，不如力求上進</h2>
      {items([
        '<strong>先設目標：</strong>做高階車款，對準日本、德國等級的高價市場。',
        '<strong>再補能力：</strong>研發帶動品牌，兩者一起支撐高階車款。',
        '<strong>找人來教：</strong>在台、日政府的協助下，向 Toyota 學 TPS（豐田式生產）和 JIT（及時生產）。',
      ])}
      <div class="lesson-block"><h3>Toyota 為什麼願意教？</h3>{steps([
        '台灣政府提供經費。',
        '可以看見台灣自行車業的做法，再回頭幫助日本自行車業。',
        '台灣和日本有共同的對手：中國大陸。',
      ])}</div>
    </section>

    <section id="operate" class="article-section">
      <h2>A-Team 怎麼運作</h2>
      {steps([
        '加入就可以學 TPS、JIT。',
        '加入免費。',
        '唯一的要求是輪流作莊，打開自己的工廠和生產線給別人看。',
        '給充分的準備時間。',
        '下次來，要看到 TPS、JIT 做得怎麼樣。',
      ])}
      <p><strong>沒有經濟要求，卻有強烈的社會壓力。</strong>來參觀的都是對手和高手，做得好不好一看就知道。不好好準備，就可能被 A-Team 除名。巨大和美利達也不保證訂單數量，只有績效好的供應商才拿得到。</p>
      <div class="lesson-block"><h3>三個發展階段</h3>{items([
        '<strong>初期：</strong>兩家龍頭帶頭公開資訊、互相參觀工廠。',
        '<strong>衝突：</strong>供應商怕技術被學走，也不清楚哪些該分享，開始不願意開放。',
        '<strong>合作：</strong>成員發現，如果被看一次就失去優勢，那本來就不是真正的優勢，於是把參觀當成進步的提醒。',
      ])}</div>
    </section>

    <section id="red-queen" class="article-section">
      <h2>紅皇后效應</h2>
      <p><strong>紅皇后效應（Red Queen Effect）</strong>：必須不斷地跑，才能停留在原來的位置。</p>
      <p>成員為了留在 A-Team，只好不斷升級和轉型。自己進步，別人也在進步，一停下來就會落後。</p>
      <div class="lesson-block"><h3>誰是最大受益人？巨大。</h3>{items([
        '<strong>對美利達：</strong>這次我來，下次換你，雙方輪流推動彼此進步。',
        '<strong>對巨大內部：</strong>「人家美利達已經跟上來了」，對手的進步成了推動自己員工的壓力。',
      ])}</div>
    </section>

    <section id="results" class="article-section">
      <h2>A-Team 的成果</h2>
      {table('表 03／台灣與大陸自行車出口', ['比較項目', '2002 年', '2006 年'], [
        ('台灣出口量', '422 萬輛', '406 萬輛'),
        ('台灣平均單價', '124 美元', '207 美元'),
        ('台灣出口金額', '5.24 億美元', '8.39 億美元'),
        ('大陸出口量', '4,556 萬輛', '5,600 萬輛'),
        ('大陸平均單價', '無資料', '34 美元'),
      ])}
      <p>台灣的出口量沒有回升，出口金額卻增加約六成，靠的是單價提高。這就是「力求上進」：不跟大陸比數量，改比價值。</p>
      {items([
        '<strong>2003 年：</strong>生產量增加 25%，庫存減少 40%，空間節省 30%。',
        '<strong>2005 年：</strong>TPS 發揮效果，成車交車時間從 30 天縮短到 14 天。',
        '<strong>還沒做到：</strong>協同研發新車型，以及用同一品牌在專賣店銷售。原因是產品設計和品牌塑造的專業不足。',
      ])}
    </section>

    <section id="next" class="article-section">
      <h2>如果我是羅祥安，下一步怎麼走</h2>
      <p>2006 年底，擔任 A-Team 會長的巨大總經理羅祥安，開始思考達成 2003 年的目標之後，下一個目標是什麼。</p>
      {proposals('A-Team 的下一步', [
        ('把重點從製造移到設計和品牌。', 'TPS 解決的是效率，沒達成的兩項目標缺的是設計和品牌能力。'),
        ('先講好分享的界線。', '哪些製程公開、哪些核心技術保留，事先訂清楚，避免再回到衝突階段。'),
        ('研發的投入和成果要對等。', '新車型開發曾因成員投入不一而不順，可以先由少數有意願的成員做小型專案，並約定成果怎麼分配。'),
      ])}
    </section>

    <section id="fifty" class="article-section">
      <h2>延伸：自行車產業的五十年</h2>
      <p>每個時期都有自己的明星產品：十速公路車 → BMX → 登山車 → 滑板車 → 碳纖車 → 電輔車。接著是共享單車、疫情熱潮，2022 年後進入產業重整，下一波推估是智慧移動。</p>
      <p>產業會重複「創新 → 爆發 → 競爭 → 飽和 → 淘汰」的循環。A-Team 當年靠高階車款走出低價競爭，但升級不是做一次就結束，這也是紅皇后效應。</p>
    </section>

    <section id="reflection" class="article-section">
      <h2>我的反思</h2>
      <div class="reflection"><p>這個個案讓我重新思考「競爭對手」的意義。我原本以為，把工廠打開給對手看，等於把優勢送出去。但 A-Team 的供應商後來發現，會因為被看一次就消失的，本來就不是真正的優勢。真正留得住的，是持續進步的能力。</p><p>我也發現，讓人進步的不一定是獎金或罰款。A-Team 不收費，卻因為下一次就輪到自己被看，每個人都不敢鬆懈。選擇和什麼樣的人待在一起，也會決定我被推著往哪裡走。</p><p>更重要的是，要先看清楚真正的對手是誰。對巨大和美利達來說，真正的威脅不是彼此，而是來自中國的低價競爭。當有共同的價值需要守護時，就要先放下彼此的敵對意識，共享資訊、研發技術，一起往前走。從 2002 年到 2006 年，台灣自行車的出口量雖然略減，卻因為品質提升、單價提高，出口金額反而增加約六成，也為台灣自行車業的未來站穩了腳步。商場如戰場，但有時候學會合作，才能守住現有的優勢，甚至有機會創造更大的獲利。</p></div>
    </section>

    <section id="sources" class="article-section">
      <h2>參考資料</h2>
      <ol class="sources"><li><a href="{ATEAM_SOURCE}" target="_blank" rel="noopener noreferrer">張朝清老師｜12/11 個案：A-Team ↗</a></li><li>〈巨大機械：A-Team 的誕生〉，國立政治大學商學院與 Ivey，個案編號 9B09MT44。</li><li>2026/12/11 課堂白板照片（同學提供）。</li><li>GII × EMID〈五十年產品成長動能的轉移（1972–2031）〉。</li><li><a href="{course_url}" target="_blank" rel="noopener noreferrer">張朝清老師｜115-1 職場即戰力課程網站 ↗</a></li></ol>
    </section>
    <a class="back-link" href="../notes.html">← 返回每週筆記</a>
  </article>
</div>'''

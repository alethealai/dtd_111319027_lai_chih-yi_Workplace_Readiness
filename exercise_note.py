"""彈性週 WFH-Q&A 作業內容（基模九：投資與成長不足），由 build.py 呼叫。"""

from archetypes_note import ARCHETYPES_SOURCE
from ateam_note import table
from xiaomi_note import items, proposals

EXERCISE_FORMAT = 'https://docs.google.com/presentation/d/192M7XzzPH2fyGX0pbemJDtmVzR2INkGZ_Kn9R_p3SLY/edit?usp=sharing'

TOC = [('question', '題目'), ('story', '故事'), ('features', '特徵'), ('problem', '問題'),
       ('causes', '構成的原因'), ('actions', '可能的對策'), ('reflection', '我的心得'), ('sources', '參考資料')]


def render_exercise(course_url):
    toc = ''.join(f'<a href="#{key}">{label}</a>' for key, label in TOC)
    return f'''
<nav class="breadcrumbs" aria-label="麵包屑"><a href="index.html">首頁</a><span aria-hidden="true">/</span><span>彈性週作業</span></nav>
<header class="article-head">
  <p class="article-meta">彈性週作業 · WFH-Q&amp;A</p>
  <h1>每天都打勾，為什麼最後還是病倒了？</h1>
  <p class="article-subtitle">我遇到的系統基模：基模九「投資與成長不足」</p>
  <div class="tags"><span>系統基模</span><span>時間管理</span><span>生活經驗</span></div>
</header>
<div class="article-layout">
  <nav class="article-toc" aria-label="本篇目錄"><p class="section-label">IN THIS EXERCISE</p>{toc}</nav>
  <article class="article-content">
    <section id="question" class="article-section">
      <h2>題目</h2>
      <p>Q1：請問你在生活經驗中，觀察或遇到哪種「系統基模」？請找一個或想一個「系統基模」，說明該「系統基模」的故事、特徵、問題與構成的原因，以及可能的對策。</p>
    </section>

    <section id="story" class="article-section">
      <h2>故事</h2>
      <p>十二月開始，我想像作息博主一樣，早起把很多事情做完，於是跟朋友約好每天早上六點起床運動、看書、做早餐。</p>
      <p>但那個月剛好是我生日，常常聚餐到很晚才回家；期末也快到了，我還在準備申請課外計畫的資料。習慣本上每天該做的事我都打了勾，看起來什麼都有做到。最後卻因為長期睡眠不足、免疫力下降，大病了一場，一切都暫停了。</p>
    </section>

    <section id="features" class="article-section">
      <h2>特徵</h2>
      {items([
        '<strong>成長看得見，代價看不見。</strong>習慣本記錄了我完成多少事，卻沒有記錄我睡了多久。',
        '<strong>一開始真的有效。</strong>每天打勾很有成就感，讓我覺得自己還能再多做一點。',
        '<strong>到了極限才突然反轉。</strong>不是慢慢變差，而是一生病就全部停下來。',
      ])}
    </section>

    <section id="problem" class="article-section">
      <h2>問題</h2>
      <p>我一直增加要做的事，卻沒有同時增加支撐這些事的「產能」，也就是睡眠和體力。早上要早起，晚上又晚睡，兩頭都在壓縮休息的時間。</p>
    </section>

    <section id="causes" class="article-section">
      <h2>構成的原因</h2>
      <p><a href="notes/archetypes.html#invest">基模九</a>由「成長上限」加上「捨本逐末」組成，在我身上剛好都有：</p>
      {table('表 01／基模九在我身上的樣子', ['結構', '在我身上的樣子'], [
        ('促進成長', '完成更多事 → 打勾、有成就感 → 再安排更多事'),
        ('成長上限', '事情變多 → 睡眠減少 → 體力下降 → 生病，全部停擺'),
        ('捨本逐末', '為了把運動、閱讀打勾而熬夜 → 看起來更健康，<br>其實睡得更少 → 身體壓力更大'),
      ])}
      <p>後來我把所有事情放進四象限分析，才發現自己很常在做<strong>緊急但不重要</strong>的事。原本重要但不緊急的事，被我拖到又重要又緊急，所以每天都被死線追著跑，做了一堆事卻好像徒勞無功。</p>
    </section>

    <section id="actions" class="article-section">
      <h2>可能的對策</h2>
      {proposals('先顧產能，再談成長', [
        ('先保留睡眠，再安排其他事。', '睡眠是產能，不是剩下來的時間。前一天晚回家，隔天就不勉強六點起床。'),
        ('替自己設上限。', '聚餐、期末和申請資料撞在一起時，先不增加新的習慣。'),
        ('待辦事項除了寫截止時間，也畫上重要程度的星等。', '先做重要的，不讓死線決定一切。'),
        ('習慣本也記錄睡眠和精神。', '不只看完成幾項，也看自己還撐不撐得住。'),
      ])}
    </section>

    <section id="reflection" class="article-section">
      <h2>我的心得</h2>
      <div class="reflection"><p>病倒在床上時，我回頭檢視這幾週待辦事項上打的勾，才發現：不重要的事永遠是不重要的，不會因為它緊急就變成重要的事。排每天的待辦和時間表時，不能只看死線，還要評估這件事有多重要。所以我現在列待辦時，除了寫上截止時間，也會多花一點時間思考它的重要程度，在旁邊畫上星等分類。</p><p>我也認知到，雖然我覺得有運動、有喝到足夠的水就是健康，但熬夜完成運動或閱讀，才是真正的捨本逐末。強逼自己把所有「好像為了健康」的任務做完，反而增加了身體的壓力，沒有達到強身健體的目標。</p><p>這就是我的「投資與成長不足」：我把每一個打勾都當成成長，卻忘了睡眠和體力才是支撐成長的產能。習慣可以一直增加，身體的產能卻不會自己變大。老師說「深根才能成長，設限才能茁壯」，對我來說，深根是先把睡眠顧好，設限是替每件事畫上星等，只留下真正重要的。先投資自己的產能，才有力氣追求更多夢想。</p></div>
    </section>

    <section id="sources" class="article-section">
      <h2>參考資料</h2>
      <ol class="sources"><li><a href="{ARCHETYPES_SOURCE}" target="_blank" rel="noopener noreferrer">張朝清老師｜系統基模九式 ↗</a></li><li><a href="{EXERCISE_FORMAT}" target="_blank" rel="noopener noreferrer">張朝清老師｜115-1 學期報告格式（題目來源）↗</a></li><li><a href="{course_url}" target="_blank" rel="noopener noreferrer">張朝清老師｜115-1 職場即戰力課程網站 ↗</a></li></ol>
    </section>
    <a class="back-link" href="index.html">← 返回首頁</a>
  </article>
</div>'''

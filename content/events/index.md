{
  title: Calendar of Events
}

<iframe id="churchtraccal" src="https://www.churchtrac.com/public_calendar?ui=8C8BAB8A&calendar=1&view=listMonth"></iframe>

<script>
  const frame = document.querySelector('#churchtraccal');
  frame.addEventListener('load', () => {
    const root = frame.contentDocument.documentElement;
    const fit = () => {
      frame.style.height = `${Math.ceil(root.getBoundingClientRect().height)}px`;
    };
    fit();
    new ResizeObserver(fit).observe(root);
  });
</script>

<div class="article-category" style="text-align: right;">
  <a href="./month.html" class="btn">View Month</a>
</div>

<link rel="stylesheet" href="/cal.css" />
<div id="calendar-js" style="clear: both;"></div>
<script src='/cal.js'></script>
<script>
  load_calendar('list');
</script>

<div class="article-category">
  <br>
  <a href="webcal://www.churchtrac.com/ical?ui=8C8BAB8A&calendar=1">iCal Calendar Subscription Link</a>
</div>

<dialog id="dialog" class="main-article text">
  <div class="article-category" style="float: right; display: block">
    <a href="javascript:void(0);" onclick="document.querySelector('#dialog').close();" style="font-weight: bold; border-radius: 30px; font-size: 12px;">X</a>
  </div>
  <h3>Narf</h3>
  <hr style="margin: 0; width: 100%;">
  <section class="article-content" style="margin-top: 0; margin-bottom: 0; overflow: scroll; height: 180px; -webkit-overflow-scrolling: auto;">
    <p style="padding-top: 8px; padding-bottom: 0; margin-top: 0; margin-bottom: 0">content</p>
  </section>
</dialog

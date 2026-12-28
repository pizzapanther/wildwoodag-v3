import requests

from filecache import filecache
from scrapfly import ScrapflyClient, ScrapeConfig, ScrapeApiResponse

@filecache(5 * 60 * 50)
def main():
  scrapfly = ScrapflyClient(key="scp-live-c6ae48196d1f41c1a18c89336c66e933")
  resp = scrapfly.scrape(ScrapeConfig(
      url="https://www.churchtrac.com/ical?ui=8C8BAB8A&calendar=1",
      unblocker=True,
      render_js=False,
      tags=[
      "player","project:default"
      ]
  ))

  # resp = requests.get("https://www.churchtrac.com/ical?ui=8C8BAB8A&calendar=1")
  return {
    "headers": {
      "Content-Type": "text/calendar"
    },
    "statusCode": 200,
    "body": resp.content
  }

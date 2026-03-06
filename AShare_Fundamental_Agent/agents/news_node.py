from core.state import AShareFundamentalState
from tools.fetchers import get_financial_news

def news_fetcher_node(state: AShareFundamentalState) -> dict:
    """
    Fetches financial news.
    """
    try:
        news_items = get_financial_news()
        if news_items:
            # Combine content from fetched news
            raw_news = "\n\n".join([item['content'] for item in news_items])
        else:
            raise Exception("No news fetched")
    except Exception as e:
        print(f"Error fetching news: {e}. Using mock data.")
        # Mock data as fallback or if fetching fails
        raw_news = """
        Title: “AI颠覆”下的失业潮究竟如何？今晚美国非农揭开真相！
        财联社3月6日讯（编辑 潇湘）尽管中东战火仍在蔓延，但投资者在周五将至少暂时性地把注意力转移回更熟悉的经济领域：美国非农就业数据。
        自上周六美以联合打击伊朗以来，地缘冲突事件一直主导着市场思维，以至于对AI很快将导致数百万白领失业的“恐惧”都被推到了次要位置。但周五公布的美国2月非农就业人数和失业率数据或将再次把这些担忧推向投资者关注的前沿。
        同时，根据数据展露出的具体细节，这些担忧甚至可能成为美联储政策制定者议程上的首要任务。
        目前，业内媒体对经济学家调查的中值共识是，2月非农就业人数或将增加5.9万人，不足1月增幅的一半。失业率预计将稳定在4.3%。
        """

    return {"raw_news": raw_news}

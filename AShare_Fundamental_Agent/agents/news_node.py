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
        动画的主角霍雨浩是白虎公爵戴浩之子，
        因武魂为精神属性的邪眸。他天赋较低且生母是妾，在公爵府饱受欺凌，
        于生母死后离家出走。途中遇到唐门门主唐雅和贝贝，并在星斗森林与百万年魂兽天梦冰蚕融合，
        还获得了死灵圣法师伊莱克斯的一丝神识。之后霍雨浩加入唐门，进入史莱克学院学习，
        结识了女扮男装的唐舞桐，两人武魂可以融合。霍雨浩在史莱克学院表现优异，和唐舞桐、贝贝等人成为新一代史莱克七怪。他们在学习和冒险过程中，不断提升实力，经历了魂师大赛、
        对抗日月帝国等一系列事件。最终霍雨浩成为情绪之神，与唐舞桐在神界结为连理。
        """

    return {"raw_news": raw_news}

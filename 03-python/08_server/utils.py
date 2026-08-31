from dotenv import load_dotenv
import requests
from bs4 import BeautifulSoup
from openai import OpenAI
import os

load_dotenv()

def extract_naver_news_content(url):
    res = requests.get(url)
    soup = BeautifulSoup(res.text, 'html.parser')
    news_text = soup.select_one('#dic_area').text.strip()
    return news_text

def make_gpt_comment(news_comment, mood):
    
    client = OpenAI(
    api_key=os.getenv('OPENAI_API_KEY')
    )

    system_msg = '''
    너는 매우 착한 댓글을 만들어주는 AI야.
    기사 내용을 보고 {mood} 분위기의 댓글을 만들어줘
    '''
    user_msg=news_comment


    gpt_res = client.responses.create(
        model='gpt-4.1-mini',
        instructions=system_msg,
        input=user_msg
    )
    results = gpt_res.output_text
    return results
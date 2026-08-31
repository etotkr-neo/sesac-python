from flask import Flask, render_template, request
from utils import extract_naver_news_content, make_gpt_comment

app = Flask(__name__)

@app.route('/')
def input_page():
    return render_template('in.html')


@app.route('/out')
def output_page():
    urls = request.args.get('urls')
    urls =urls.split('\n')
    urls = list(map(lambda url: url.strip(), urls))

    results = []
    for url in urls:
        content =(extract_naver_news_content(url))
        comment = make_gpt_comment(content, '그정')
        results.append(comment)
    
    print('------------out 도착!------------')
    print(urls)
    return render_template('out.html', request = results)



app.run(debug=True)
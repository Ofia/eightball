from flask import Flask, render_template, request, redirect, url_for, session
import random

app = Flask(__name__)

app.secret_key = 'your-secret-key-here-change-this'

# Your 8-ball answers
answers = [
    'Yes - definitely.',
    'It is decidedly so.',
    'Without a doubt.',
    'Reply hazy, try again.',
    'Ask again later.',
    'Better not tell you now.',
    'My sources say no.',
    'Outlook not so good.',
    'Very doubtful.'
]

@app.route('/')
def home():
    question = session.get('question')
    answer = session.get('answer')
    session.clear()
    return render_template('index.html', question=question, answer=answer)

@app.route('/shake', methods=['POST'])
def shake():
    question = request.form.get('question')
    answer = random.choice(answers)
    session['question'] = question
    session['answer'] = answer
    return redirect(url_for('home'))

if __name__ == '__main__':
    app.run(debug=True)
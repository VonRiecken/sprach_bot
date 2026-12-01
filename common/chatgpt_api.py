import os
import openai

import common.user_prefs as upf

chatgpt_key = os.environ['CHATGPT_KEY']
client = openai.OpenAI(api_key=chatgpt_key)


def question_script(language='german',
                    level='c1',
                    topics=['any langauge aspect']) -> str:
    script = f"""
  Teach me {language}. I want to practice {topics} at a {level} proficiency level.
  Generate a multiple-choice question in {language} covering {topics} at my proficiency level.
  """
    return script


def chatgpt_question(script: str):  # -> str:
    completion = client.chat.completions.create(
        model='gpt-4o',  #gpt-3.5-turbo
        messages=[{
            'role':
            'system',
            'content':
            '''provide a multiple choice question with the format:
            Question:
            Answer:
            The proficiency level is very important. Ask the question is the language specified but keep the headings in English.'''
        }, {
            'role': 'user',
            'content': script
        }])
    return completion.choices[0].message.content


def chatgpt_explanation(user_id):  # -> str:
    data = upf.load_preferences()
    question = 'Question: ' + data['users'][user_id]['current_question'][
        'question'] + '\nAnswer: ' + data['users'][user_id]['current_question']['answer']
    completion = client.chat.completions.create(
        model='gpt-4o',  #gpt-3.5-turbo
        messages=[{
            'role':
            'system',
            'content':
            '''Teach me a language. Explain the answer in English to the provided quiz question.'''
        }, {
            'role': 'user',
            'content': question
        }])
    return completion.choices[0].message.content


# answer to be saved and worked on
def get_question(language='german', level='c1', topics=['any']):
    question_full = chatgpt_question(
        question_script(language=language, level=level, topics=topics))

    return question_full


def send_question(user_id):
    user_prefs = upf.load_preferences()['users']
    user = user_id
    language = user_prefs[user]['current_language']
    level = user_prefs[user]['proficiency'][language]
    topics = user_prefs[user]['topics']
    raw_question = get_question(language=language, level=level, topics=topics)
    # raw_question = 'Question: ' + user_prefs[user]['current_question'][
    #     'question'] + '\nAnswer: ' + user_prefs[user]['current_question'][
    #         'answer']
    upf.save_question(user_id=user, raw_question=raw_question)
    user_prefs = upf.load_preferences()['users']
    question = user_prefs[user]['current_question']['question']
    answer = user_prefs[user]['current_question']['answer']

    return question, answer

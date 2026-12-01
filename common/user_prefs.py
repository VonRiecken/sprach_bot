import json
import os
import re

file_path = 'users/user_preferences.json'


def load_preferences():
  if not os.path.exists(file_path) or os.path.getsize(file_path) == 0:
    return {'users': {}}
  with open(file_path, 'r') as file:
    return json.load(file)


def save_preferences(data):
  with open(file_path, 'w') as file:
    json.dump(data, file, indent=4)


def set_preferences(user_id, key=None, next_key=None, value=None):
  data = load_preferences()
  users = data['users']
  if user_id not in users:
    users[user_id] = {}
    users[user_id]['proficiency'] = {}
    users[user_id]['current_language'] = 'any random language'
    users[user_id]['topics'] = ['any aspect']
  if key is not None and next_key is None:
    users[user_id][key] = value
  if key is not None and next_key is not None:
    users[user_id][key][next_key] = value
  save_preferences(data)


def print_preferences(user_id):
  data = load_preferences()
  user = data['users'][user_id]
  language = user['current_language']
  proficiency = user['proficiency'][language]
  topics = user['topics']
  to_print = f'''User: {user_id} 
  Language: {language} 
  Proficiency: {proficiency} 
  Current Topics: {topics}'''

  return to_print


def split_question(question_full):
  if not isinstance(question_full, str):
    raise ValueError("question_full must be a string")

  question_match = re.search(r'Question:(.*?)Answer:', question_full,
                             re.DOTALL)
  answer_match = re.search(r'Answer:(.*)', question_full, re.DOTALL)

  if not question_match and not answer_match:
    return None

  question = question_match.group(1).strip()
  answer = answer_match.group(1).strip()

  return question, answer


def save_question(user_id, raw_question):
  data = load_preferences()
  if not data['users'][user_id].get('current_question'):
    data['users'][user_id]['current_question'] = {'question': '', 'answer': ''}
  question_split = split_question(raw_question)
  question = question_split[0]
  answer = question_split[1]
  data['users'][user_id]['current_question']['question'] = question
  data['users'][user_id]['current_question']['answer'] = answer
  save_preferences(data)

## send_question is used when the question isn't accessed from the json 
# 
# def send_question(user_id):
#   user_prefs = load_preferences()['users']
#   user = user_id
#   language = user_prefs[user]['current_language']
#   level = user_prefs[user]['proficiency'][language]
#   topics = user_prefs[user]['topics']
#   # raw_question = get_question(language=language,
#   #                                  level=level,
#   #                                  topics=topics)
#   raw_question = 'Question: ' + user_prefs[user]['current_question'][
#       'question'] + '\nAnswer: ' + user_prefs[user]['current_question'][
#           'answer']
#   save_question(user_id=user, raw_question=raw_question)
#   user_prefs = load_preferences()['users']
#   question = user_prefs[user]['current_question']['question']
#   answer = user_prefs[user]['current_question']['answer']

#   return question, answer

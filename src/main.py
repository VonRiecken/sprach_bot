import os
import discord as disc

import common.chatgpt_api as cht
import common.user_prefs as upf

intent = disc.Intents.default()
intent.messages = True
intent.message_content = True
client = disc.Client(intents=intent)

bot_token = os.environ['TOKEN']

users = upf.load_preferences()['users']
awaiting_answer = {}


@client.event
async def on_ready():
  print('We have logged in as {0.user}'.format(client))


@client.event
async def on_message(message):
  if message.author == client.user:
    return

  user_id = message.author.global_name
  msg = message.content

  if user_id not in users:
    upf.set_preferences(user_id)

  if user_id in awaiting_answer:
    right_answer = awaiting_answer[user_id]
    answer = msg.lower()
    if answer.startswith(right_answer[:1].lower()):
      await message.channel.send(
          embed=create_embed('Correct!', disc.Color.green()))
      del awaiting_answer[user_id]
    else:
      await message.channel.send(
          embed=create_embed('Try again!', disc.Color.red()))
    return

  match message:
    case _ if msg.startswith('$hello'):
      await message.channel.send('Hello!')
    case _ if msg.startswith('$language '):
      language = message.content.replace('$language', '').strip()
      if language != '':
        upf.set_preferences(user_id,
                            'current_language',
                            value=language)
        await message.channel.send(
            f"You're language preference has been changed to {language}")
    case _ if msg.startswith('$level '):
      proficiency = message.content.replace('$level', '').strip()
      if proficiency != '':
        current_language = upf.load_preferences()['users'][
            user_id]['current_language']
        upf.set_preferences(user_id, 'proficiency',
                            current_language, proficiency)
        await message.channel.send(
            f"You're language proficiency level has been changed to {proficiency} level"
        )
    case _ if msg.startswith('$topics '):
      topics = [word for word in message.content.split() if "$" not in word]
      if topics != []:
        upf.set_preferences(user_id, 'topics', value=topics)
        await message.channel.send(f'Questions on {topics} will asked')

    case _ if msg.startswith('$question'):
      question_answer = cht.send_question(user_id)
      question = question_answer[0]
      right_answer = question_answer[1]
      awaiting_answer[user_id] = right_answer
      await message.channel.send(f'{question}')

    case _ if msg.startswith('$explain'):
      await message.channel.send(
          cht.chatgpt_explanation(user_id=user_id))

    case _ if msg.startswith('$show'):
      await message.channel.send(
          upf.print_preferences(user_id=user_id))
    case _:
      if message.author != client.user:
        await message.channel.send(
            'Unknown command. Please use the commands given and in the correct format.'
        )


def create_embed(message, color):
  return disc.Embed(description=message, color=color)


client.run(bot_token)

from autogen_agentchat.agents import AssistantAgent
from autogen_ext.models.openai import OpenAIChatCompletionClient
from autogen_agentchat.messages import TextMessage, MultiModalMessage
from autogen_agentchat.teams import RoundRobinGroupChat
from autogen_agentchat.ui import Console
from autogen_core import Image as AGImage

import asyncio
from io import BytesIO
import requests
from dotenv import load_dotenv
from PIL import Image
from autogen_core import CancellationToken
from autogen_agentchat.base import TerminationCondition, TerminatedException, Handoff
from autogen_agentchat.conditions import *
from autogen_agentchat.agents import UserProxyAgent


load_dotenv()
import os
open_api_key = os.getenv('OPEN_AI_KEY')

openai_model_client2 = OpenAIChatCompletionClient(
    model="gpt-4o-2024-08-06",
    api_key=os.getenv('OPEN_AI_KEY'))
# Below use case for -> We can insert human agent (UserProxyAgent) during the team's run

agent_1 =AssistantAgent('agent_1', model_client=openai_model_client2, 
                               system_message='You are a helpful agent.'
                               )
user_agent = UserProxyAgent('user_agent', description='User proxy agent',
                             input_func=input)

termination_condition_1 = TextMentionTermination("approved")


math_team = RoundRobinGroupChat(participants=[agent_1, user_agent], 
                           termination_condition= termination_condition_1
                           )

# Below use case for -> Once the run terminates -- feedback will be taken for the next run

story_telling_agent =AssistantAgent('story_telling_agent', model_client=openai_model_client2)

hero = AssistantAgent('hero', model_client= openai_model_client2)

guide = AssistantAgent('guide', model_client=openai_model_client2)


termination_condition_1 = TextMentionTermination("approved")

'''

math_team = RoundRobinGroupChat(participants=[story_telling_agent, hero, guide], 
                          max_turns=1)

async def main():
    
    while True:
       task = "Write a story about a flower in 3 lines"
       result = math_team.run_stream(task=task)
       await Console(result)
       feedback = input("Enter feedback, type 'Exit' if you wanto finish the Q&A \n")
       if feedback.strip()=='Exit':
          break
       else:
          task = feedback
    #await Console(stream)
'''
#Handoff  - Meaning an agent can 'handoff' to a human user.


lazy_agent = AssistantAgent(
   name = "Lazy_Agent",
   model_client= openai_model_client2,
   handoffs=[Handoff(target='user', message='Transfering to user')],
   system_message='If you cannot complete the task, just transfer it to user. When donw, say "TERMINATE"'
)

terminate_condition = HandoffTermination('user') & TextMentionTermination('TERMINATE') 

lazy_team = RoundRobinGroupChat(participants=[lazy_agent], termination_condition=terminate_condition)
feedback = 'I want a poem on the sea'


async def main():
  task='Tell me a story about a brave knight in less tha 10 words'
  result = lazy_team.run_stream(task=task)
  await Console(result)
  await Console(lazy_team.run_stream(task=feedback))
if __name__== "__main__":
  asyncio.run(main())


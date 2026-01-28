import os
import pygame
import eel

from engine.features import *
from engine.command import *

eel.init("engine/www")

#playAssistantSound()ma
play_assistant_sound()
os.system('start msedge.exe --app="http://localhost:8080/index.html"')

eel.start ('index.html',mode=None, host='localhost', port=8080,block=True)

 
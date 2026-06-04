
from enum import Enum 
import pyray as pr
from math import sin

class States(Enum):

	INTRO = 1

	GAME = 2

	PAUSE = 3

class StateMachine:

	def __init__(self,init,soundmanager,backgrounds):

		self.state = init
		self.sounds = soundmanager
		self.backgrounds = backgrounds

		self.timer= 0
		self.alphavalue = 255
		self.sinsign = -1

		self.intro_image = pr.load_image(self.backgrounds[1])
		self.tech_back_image = pr.load_image(self.backgrounds[2])
		self.pause_image = pr.load_image(self.backgrounds[3])

		self.intro_texture = pr.load_texture_from_image(self.intro_image)
		self.tech_back_texture = pr.load_texture_from_image(self.tech_back_image)
		self.pause_texture = pr.load_texture_from_image(self.pause_image)

	def sin_value(self):

		
		self.timer += 0.15

		self.alphavalue = 127.5 + 127.5*sin(self.timer*0.2)


		return int(self.alphavalue)

	def intro_update(self):
		print(self.sin_value())
		pr.begin_drawing()
		pr.clear_background(pr.BLACK)
		
		pr.draw_texture(self.intro_texture,
						20,50,pr.WHITE)

		pr.draw_text("Press Enter to start",248,498,40,pr.Color(0,0,0,self.sin_value()))
		pr.draw_text("Press Enter to start",250,500,40,pr.Color(10,50,200,self.sin_value()))
		
		pr.draw_text("GAME TITLE",20,20,30,pr.GREEN)
		pr.end_drawing()
		
	def game_update(self):

		pr.begin_drawing()
		pr.clear_background(pr.BLACK)

		pr.draw_texture(self.tech_back_texture,0,0,pr.Color(200,200,200,255))

		pr.draw_text("YOU'RE IN THE GAME NOW!",20,20,30,pr.GREEN)
		pr.end_drawing()

	def pause_update(self):

		pr.begin_drawing()
		pr.clear_background(pr.BLACK)

		pr.draw_texture(self.tech_back_texture,0,0,pr.Color(200,150,140,255))
		pr.draw_texture(self.pause_texture,50,50,pr.WHITE)

		pr.draw_text("Press ESC to return to game.",78,498,40,pr.Color(0,0,0,self.sin_value()))
		pr.draw_text("Press ESC to return to game.",80,500,40,pr.Color(10,50,200,self.sin_value()))
		pr.end_drawing()		

	def update(self):

		match self.state:

			case States.INTRO:
				self.intro_update()

			case States.GAME:
				self.sounds.change_music(self.sounds.default_volume,2)
				self.game_update()

			case States.PAUSE:
				self.pause_update()


class SoundManager:

	def __init__(self,resource_list,default_volume):
		self.resources = resource_list
		self.current_music = None
		self.current_track_number = None
		self.default_volume = default_volume

		pr.init_audio_device()

	def __exit__(self, exc_type, exc, tb):
		print("CLOSING AND CLOSING AUDIO DEVICE")
		pr.close_audio_device()

	def play_music(self,volume,track):

		if not track > len(self.resources):
			self.current_music = pr.load_music_stream(self.resources[track-1])
			self.current_track_number = track
		else:
			print("track number not found, defaulting to track 0")
			self.current_music = pr.load_music_stream(self.resources[0])
		
		
		pr.play_music_stream(self.current_music)
		pr.set_music_volume(self.current_music,volume)

	def update_music(self):

		if self.current_music:
			pr.update_music_stream(self.current_music)

	def change_music(self,volume,track):

		if track == self.current_track_number:
			
			return

		else:
			pr.stop_music_stream(self.current_music)
			pr.unload_music_stream(self.current_music)

			self.current_track_number = track

			self.current_music = pr.load_music_stream(self.resources[track-1])

			pr.play_music_stream(self.current_music)
			pr.set_music_volume(self.current_music,volume)


class Controls:

	def __init__(self, statemachine):

		self.statemachine = statemachine

	def _input(self):
		
		if pr.is_key_pressed(pr.KEY_ENTER) and self.statemachine.state == States.INTRO:
			self.statemachine.state = States.GAME
			print("changed state")

		if (pr.is_key_pressed(pr.KEY_ESCAPE) 
			and self.statemachine.state == States.PAUSE):

			self.statemachine.state = States.GAME


		elif (pr.is_key_pressed(pr.KEY_ESCAPE) 
			and self.statemachine.state == States.GAME):

			self.statemachine.state = States.PAUSE

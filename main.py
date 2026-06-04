import pyray as pr
import asyncio
from classes import *
import assets  as asset

async def main():

    #async Initialization

    pr.init_window(800, 600, "State Machine for Web v1.0")
    pr.set_exit_key(pr.KEY_NULL)

    global_volume = 0.3

    soundman = SoundManager(asset.music_tracks,global_volume)
    soundman.play_music(global_volume,1)

    state = StateMachine(States.INTRO,soundman,asset.backgrounds)

    controls = Controls(state)

    while not pr.window_should_close():

        #UPDATES   

        state.update()
        soundman.update_music()
        controls._input()

        await asyncio.sleep(0)

    pr.close_window()

if __name__ == "__main__":
    asyncio.run(main())
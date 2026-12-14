// Plays foleykit sounds with the Web Audio API. No dependencies.
// Sounds are CC0; this file is MIT.

export type Sound = {
  /** catalogue id, e.g. "ui.click" */
  id: string
  /** a data: URI for short sounds, a URL for long ones */
  src: string
  seconds: number
  loop: boolean
  /** seconds from the start of the file: where it becomes audible, where it is loudest (null for loops), where it has faded out */
  onset: number
  peak: number | null
  end: number
  /** loudness of its loudest 400 ms (LUFS) */
  lufs: number
}

export type PlayOptions = {
  /** gain, 1 = as rendered */
  volume?: number
  /** playback rate, 2 = an octave up and twice as fast */
  rate?: number
  /** repeat; defaults to the sound's own `loop` */
  loop?: boolean
}

export type Playing = { stop: (fadeSeconds?: number) => void }

let context: AudioContext | null = null
const buffers = new Map<string, Promise<AudioBuffer>>()

function audio(): AudioContext {
  if (!context) context = new AudioContext()
  return context
}

/** Fetch and decode a sound ahead of time, so the first play is instant. */
export function preload(sound: Sound): Promise<AudioBuffer> {
  let buffer = buffers.get(sound.src)
  if (!buffer) {
    buffer = fetch(sound.src)
      .then((response) => response.arrayBuffer())
      .then((data) => audio().decodeAudioData(data))
    buffer.catch(() => buffers.delete(sound.src))
    buffers.set(sound.src, buffer)
  }
  return buffer
}

/** Play a sound. Browsers only allow audio after the user has interacted with the page. */
export async function play(sound: Sound, options: PlayOptions = {}): Promise<Playing> {
  const ctx = audio()
  if (ctx.state === "suspended") await ctx.resume()
  const source = ctx.createBufferSource()
  const gain = ctx.createGain()
  source.buffer = await preload(sound)
  source.loop = options.loop ?? sound.loop
  source.playbackRate.value = options.rate ?? 1
  gain.gain.value = options.volume ?? 1
  source.connect(gain).connect(ctx.destination)
  source.start()
  return {
    stop(fadeSeconds = 0.05) {
      const now = ctx.currentTime
      gain.gain.setTargetAtTime(0, now, fadeSeconds / 3)
      source.stop(now + fadeSeconds)
    },
  }
}

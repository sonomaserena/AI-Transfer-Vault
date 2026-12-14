"use client"

// React hook for foleykit sounds. MIT.
import { useCallback, useEffect, useRef } from "react"

import { play, preload, type Playing, type PlayOptions, type Sound } from "@/registry/foleykit/lib/foleykit-player"

/** Returns [play, stop]. The sound is preloaded on mount and stopped on unmount. */
export function useSound(sound: Sound, options: PlayOptions = {}) {
  const playing = useRef<Playing[]>([])
  const defaults = useRef(options)
  defaults.current = options

  useEffect(() => {
    preload(sound).catch(() => {})
    return () => {
      playing.current.forEach((p) => p.stop())
      playing.current = []
    }
  }, [sound])

  const start = useCallback(
    async (override: PlayOptions = {}) => {
      const p = await play(sound, { ...defaults.current, ...override })
      playing.current.push(p)
      return p
    },
    [sound],
  )

  const stop = useCallback((fadeSeconds?: number) => {
    playing.current.forEach((p) => p.stop(fadeSeconds))
    playing.current = []
  }, [])

  return [start, stop] as const
}

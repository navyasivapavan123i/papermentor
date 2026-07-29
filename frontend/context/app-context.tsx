'use client'

import { ReactNode, createContext, useContext } from 'react'

const AppContext = createContext({ theme: 'dark' })

export function AppContextProvider({ children }: { children: ReactNode }) {
  return <AppContext.Provider value={{ theme: 'dark' }}>{children}</AppContext.Provider>
}

export function useAppContext() {
  return useContext(AppContext)
}

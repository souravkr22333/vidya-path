import type { Metadata } from 'next'
import { Inter } from 'next/font/google'
import './globals.css'
import { AuthProvider } from './context/AuthContext'
import Navbar from './components/Navbar'
import Footer from './components/footer'

const inter = Inter({ subsets: ['latin'] })

export const metadata: Metadata = {
  title: 'College Predictor - JEE Mains & Advanced',
  description: 'Predict your college based on JEE Mains and Advanced ranks',
}

export default function RootLayout({
  children,
}: {
  children: React.ReactNode
}) {
  return (
    <html lang="en">
      <body className={inter.className}>
        <AuthProvider>
          <Navbar />
          <div className="min-h-screen bg-gray-50">
            {children}
          </div>
          <Footer />
        </AuthProvider>
      </body>
    </html>
  )
}

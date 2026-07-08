import type { Metadata } from 'next'
import { Inter } from 'next/font/google'
// @ts-ignore: Side-effect CSS import - declaration for '*.css' may be missing in TS config
import 'bootstrap/dist/css/bootstrap.min.css'
// @ts-ignore: Side-effect CSS import - declaration for '*.css' may be missing in TS config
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
      <body className='min-h-full'>
        <AuthProvider>
          <Navbar />
<div className="flex-1">
            {children}
          </div>
          <Footer />
        </AuthProvider>
      </body>
    </html>
  )
}

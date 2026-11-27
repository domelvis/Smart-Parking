/** @type {import('tailwindcss').Config} */
module.exports = {
  content: [
    './src/**/*.{js,ts,jsx,tsx,mdx}',
  ],
  theme: {
    extend: {
      colors: {
        background: '#0a0a0a',
        surface: '#161616',
        primary: '#3b82f6',
        accent: '#22c55e',
      },
    },
  },
  plugins: [],
}

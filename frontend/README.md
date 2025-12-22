# WhiteCoat AI Frontend

A modern Next.js frontend for the WhiteCoat AI medical assistant chatbot, built with Shadcn UI and a medical-themed design.

## Features

- 🏥 Medical-themed UI with gradient colors and professional styling
- 💬 Real-time chat interface with backend integration
- 🎨 Shadcn UI components for a polished look
- 📱 Responsive design for all devices
- ⚡ Fast and optimized with Next.js 14

## Prerequisites

- Node.js 18.17.0 or higher
- npm or yarn
- Backend server running on `http://localhost:8000`

## Installation

1. Install dependencies:
```bash
npm install
```

2. Make sure you're using Node.js 18+:
```bash
nvm use 18
```

3. Start the development server:
```bash
npm run dev
```

4. Open [http://localhost:3000](http://localhost:3000) in your browser.

## Project Structure

```
frontend/
├── app/
│   ├── layout.tsx      # Root layout
│   ├── page.tsx        # Main chat page
│   └── globals.css     # Global styles with medical theme
├── components/
│   └── ui/             # Shadcn UI components
│       ├── button.tsx
│       ├── card.tsx
│       ├── input.tsx
│       ├── scroll-area.tsx
│       ├── avatar.tsx
│       └── separator.tsx
├── lib/
│   └── utils.ts        # Utility functions
└── package.json
```

## Backend Integration

The frontend connects to the backend API at `http://localhost:8000/chat`. Make sure your backend server is running before starting the frontend.

## Available Scripts

- `npm run dev` - Start development server
- `npm run build` - Build for production
- `npm run start` - Start production server
- `npm run lint` - Run ESLint

## Technologies Used

- **Next.js 14** - React framework
- **TypeScript** - Type safety
- **Tailwind CSS** - Styling
- **Shadcn UI** - Component library
- **Radix UI** - Accessible primitives
- **Lucide React** - Icons
- **Axios** - HTTP client

## Medical Theme

The UI features a medical-themed color scheme with:
- Blue and teal gradients
- Professional medical icons (stethoscope)
- Clean, modern design
- Accessible color contrasts


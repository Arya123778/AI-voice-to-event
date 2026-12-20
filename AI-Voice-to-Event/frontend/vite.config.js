import { defineConfig } from "vite";
import react from "@vitejs/plugin-react";

// Dev server runs on port 5173, which matches FRONTEND_URL in .env (CORS).
export default defineConfig({
  plugins: [react()],
  server: { port: 5173 },
});

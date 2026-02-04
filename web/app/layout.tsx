import "./globals.css";

export const metadata = {
  title: "AI Interior Design Assistant",
  description: "Room analysis and furniture visualization"
};

export default function RootLayout({ children }: { children: React.ReactNode }) {
  return (
    <html lang="en">
      <body>
        <div className="page">
          <header className="header">
            <h1>AI Interior Design Assistant</h1>
            <p>Upload a room photo to get recommendations and preview them.</p>
          </header>
          <main className="main">{children}</main>
        </div>
      </body>
    </html>
  );
}

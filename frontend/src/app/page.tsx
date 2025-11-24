import ChatInterface from '@/components/ChatInterface';

export default function Home() {
  return (
    <main className="min-h-screen bg-gray-50">
      <div className="container mx-auto py-8">
        <h1 className="text-4xl font-bold text-center mb-8">
          LangChain Chatbot Portfolio
        </h1>
        <ChatInterface />
      </div>
    </main>
  );
}

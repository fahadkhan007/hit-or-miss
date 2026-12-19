import Status from "./components/StatusDot"
import ChatForm from "./components/ChatForm"

function App() {
  return (
    <main>
      <header>
      <h1>hit-or-miss</h1>
      <p>Each question is answered on its own.</p>
      <Status/>
      </header>
      <ChatForm/>
    </main>
  );
}

export default App;
import { Button } from "./ui/button";
import { Textarea } from "./ui/textarea"


const ChatForm= (()=>{
    return (
        <section space-y-4>
            <Textarea rows={3} placeholder="Type your message..."/>
            <Button type="button">send</Button>
        </section>
    )
})

export default ChatForm;
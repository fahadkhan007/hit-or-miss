const BASE: string = import.meta.env.VITE_API_URL ?? "http://127.0.0.1:8000";

export async function getHealth(): Promise<boolean> {
    try{
        const res=fetch(`${BASE}/health`);
        return (await res).ok;
    }catch{
        return false;
    }
    
}
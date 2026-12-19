import { getHealth } from "../api";
import { useState, useEffect } from "react";


export default function StatusDot() {
    const [online, setOnline]=useState<boolean | null>(null);

    useEffect(() => {
        getHealth().then(setOnline);
    }, []);

    const label = online === null ? "checking...":online?"backend online":"backend offline";
    const color=online===null? "bg-gray-400":online? "bg-green-600":"bg-red-600";

    return (
    <span className="inline-flex items-center gap-2 text-sm text-muted-foreground">
      <span className={`size-2.5 rounded-full ${color}`} />
      {label}
    </span>
  );
}





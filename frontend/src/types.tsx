export type Mode = "plain" | "checked";
export type Outcome = "hit" | "rejected" | "miss";
export type FailedCheck =
  | "numbers"
  | "qualifiers"
  | "entities"
  | "negation"
  | "intent";

export interface ChatRequest {
  prompt: string;
  mode: Mode;
}

export interface ChatMeta {
  outcome: Outcome;
  similarity: number | null;
  matched_prompt: string | null;
  failed_check: FailedCheck | null;
  latency_ms: number;
}

export interface ChatResponse {
  answer: string;
  meta: ChatMeta;
}

export interface Stats {
  total: number;
  hits: number;
  rejected: number;
  misses: number;
  hit_rate: number;
  avg_cache_latency_ms: number | null;
  avg_llm_latency_ms: number | null;
  tokens_saved: number;
}

export interface LogEntry {
  id: string;
  created_at: string;
  prompt: string;
  mode: Mode;
  outcome: Outcome;
  similarity: number | null;
  matched_prompt: string | null;
  failed_check: FailedCheck | null;
  cache_latency_ms: number | null;
  llm_latency_ms: number | null;
  tokens_saved: number | null;
}
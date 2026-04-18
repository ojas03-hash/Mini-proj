export type Listener = (data: any) => void;

export class EventBus {
  private listeners: Map<string, Listener[]> = new Map();

  subscribe(event: string, callback: Listener): () => void {
    if (!this.listeners.has(event)) {
      this.listeners.set(event, []);
    }
    this.listeners.get(event)!.push(callback);
    
    return () => {
      const callbacks = this.listeners.get(event);
      if (callbacks) {
        const index = callbacks.indexOf(callback);
        if (index > -1) callbacks.splice(index, 1);
      }
    };
  }

  publish(event: string, data: any): void {
    if (!this.listeners.has(event)) return;
    this.listeners.get(event)?.forEach((callback) => callback(data));
  }

  clear(event?: string): void {
    if (event) {
      this.listeners.delete(event);
    } else {
      this.listeners.clear();
    }
  }
}
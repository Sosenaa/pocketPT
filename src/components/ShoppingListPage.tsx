import { useEffect, useRef, useState } from "react";
import type { CSSProperties } from "react";
import { Link, useNavigate } from "react-router-dom";
import { API_BASE_URL } from "../api";
import type { ShoppingItem, ShoppingList } from "../types/shopping";
import UiIcon from "./UiIcon";

type Filter = "all" | "remaining" | "basket";

export default function ShoppingListPage() {
  const navigate = useNavigate();
  const [list, setList] = useState<ShoppingList | null>(null);
  const [loading, setLoading] = useState(true);
  const [busy, setBusy] = useState<string | null>(null);
  const [error, setError] = useState("");
  const [message, setMessage] = useState("");
  const [needsReload, setNeedsReload] = useState(false);
  const [filter, setFilter] = useState<Filter>("all");
  const [search, setSearch] = useState("");
  const [name, setName] = useState("");
  const [quantity, setQuantity] = useState("");
  const request = useRef<AbortController | null>(null);
  const mutation = useRef(false);
  const nameInput = useRef<HTMLInputElement>(null);

  useEffect(() => {
    const controller = new AbortController();
    request.current = controller;
    async function load() {
      try {
        const response = await fetch(`${API_BASE_URL}/api/shoppingList`, { credentials: "include", signal: controller.signal });
        if (response.status === 401) { navigate("/Login"); return; }
        if (!response.ok) throw new Error("Could not load your shopping list. Try refreshing the list.");
        const data: ShoppingList = await response.json();
        if (!controller.signal.aborted) setList(data);
      } catch (err) {
        if (!controller.signal.aborted) setError(err instanceof Error ? err.message : "Could not load your shopping list.");
      } finally {
        if (!controller.signal.aborted) setLoading(false);
      }
    }
    void load();
    return () => { controller.abort(); request.current?.abort(); };
  }, [navigate]);

  async function refreshList() {
    if (mutation.current) return;
    mutation.current = true;
    const controller = new AbortController();
    request.current = controller;
    setBusy("refresh");
    setError("");
    setMessage("");
    try {
      const response = await fetch(`${API_BASE_URL}/api/shoppingList`, { credentials: "include", signal: controller.signal });
      if (response.status === 401) { navigate("/Login"); return; }
      if (!response.ok) throw new Error("Could not refresh your shopping list. Please try again.");
      const data: ShoppingList = await response.json();
      if (!controller.signal.aborted) { setList(data); setNeedsReload(false); setMessage("Shopping list updated."); }
    } catch (err) {
      if (!controller.signal.aborted) setError(err instanceof Error ? err.message : "Could not refresh your shopping list.");
    } finally {
      mutation.current = false;
      if (!controller.signal.aborted) setBusy(null);
    }
  }

  async function changeList(key: string, path: string, method: "POST" | "PATCH" | "DELETE", body?: object) {
    if (mutation.current || needsReload) return false;
    mutation.current = true;
    const controller = new AbortController();
    request.current = controller;
    setBusy(key);
    setError("");
    setMessage("");
    try {
      const response = await fetch(`${API_BASE_URL}/api/shoppingList/items${path}`, {
        method, credentials: "include", signal: controller.signal,
        ...(body ? { headers: { "Content-Type": "application/json" }, body: JSON.stringify(body) } : {}),
      });
      if (response.status === 401) { navigate("/Login"); return false; }
      const data = await response.json();
      if (response.status === 409 && !controller.signal.aborted) setNeedsReload(true);
      if (!response.ok) throw new Error(data.error || "Could not save the shopping list. Please try again.");
      if (controller.signal.aborted) return false;
      setList(data as ShoppingList);
      return true;
    } catch (err) {
      if (!controller.signal.aborted) setError(err instanceof Error ? err.message : "Could not save your shopping list.");
      return false;
    } finally {
      mutation.current = false;
      if (!controller.signal.aborted) setBusy(null);
    }
  }

  async function toggleBasket(item: ShoppingItem) {
    const saved = await changeList(item.id, `/${encodeURIComponent(item.id)}`, "PATCH", { in_basket: !item.in_basket, plan_id: list?.plan_id });
    if (saved) setMessage(`${item.name} ${item.in_basket ? "moved back to your list" : "added to your basket"}.`);
  }

  async function addItem(event: React.FormEvent<HTMLFormElement>) {
    event.preventDefault();
    const saved = await changeList("add", "", "POST", { name: name.trim(), quantity: quantity.trim() });
    if (saved) {
      setName(""); setQuantity(""); setFilter("all"); setSearch("");
      setMessage(`${name.trim()} added to your shopping list.`);
      nameInput.current?.focus();
    }
  }

  async function removeItem(item: ShoppingItem) {
    const saved = await changeList(item.id, `/${encodeURIComponent(item.id)}`, "DELETE");
    if (saved) setMessage(`${item.name} removed from your additions.`);
  }

  const items = list?.items ?? [];
  const inBasket = items.filter(item => item.in_basket).length;
  const remaining = items.length - inBasket;
  const progress = items.length ? Math.round(inBasket / items.length * 100) : 0;
  const visible = items.filter(item => (filter === "all" || (filter === "basket" ? item.in_basket : !item.in_basket))
    && item.name.toLocaleLowerCase().includes(search.trim().toLocaleLowerCase()));
  const disabled = busy !== null || needsReload || loading || list === null;

  function renderItem(item: ShoppingItem) {
    return <li key={item.id} className={`pt-shopping-item${item.in_basket ? " is-in-basket" : ""}`}>
      <label className="pt-shopping-item-label">
        <input type="checkbox" checked={item.in_basket} disabled={disabled} onChange={() => void toggleBasket(item)} aria-label={`${item.in_basket ? "Remove" : "Put"} ${item.name} ${item.in_basket ? "from" : "in"} basket`} />
        <span className="pt-shopping-check" aria-hidden="true">{item.in_basket && <UiIcon name="check" size={16} />}</span>
        <span className="pt-shopping-item-text"><strong>{item.name}</strong><small>{busy === item.id ? "Saving…" : item.source === "custom" ? "Your addition" : item.measurement_state.replaceAll("_", " ")}</small></span>
        <span className="pt-shopping-amount">{item.source === "plan" && item.grams != null ? `${new Intl.NumberFormat("en-GB", { maximumFractionDigits: 0 }).format(item.grams)} g` : item.quantity || "As needed"}</span>
      </label>
      {item.source === "custom" && <button type="button" className="pt-shopping-remove" disabled={disabled} aria-label={`Remove ${item.name} from shopping list`} title="Remove your addition" onClick={() => void removeItem(item)}><UiIcon name="trash" size={18} /></button>}
    </li>;
  }

  return <main className="pt-shopping-page">
    <header className="pt-diet-header">
      <div className="pt-diet-title"><UiIcon name="bag" size={34} /><div><h1>Shopping List</h1><p>A little planning. Everything you need.</p></div></div>
      <button type="button" className="pt-shopping-secondary" disabled={busy !== null || loading} onClick={() => void refreshList()}><UiIcon name="refresh" size={16} />{busy === "refresh" ? "Refreshing…" : "Refresh list"}</button>
    </header>
    {error && <div className="pt-shopping-message is-error" role="alert">{error}</div>}
    <p className={`pt-shopping-message is-success${message ? "" : " is-empty"}`} role="status">{message}</p>
    {loading ? <section className="pt-panel pt-empty" role="status">Loading your shopping list…</section> : list && <>
      <div className="pt-shopping-stats"><div><UiIcon name="bag" /><span><strong>{items.length}</strong>Total ingredients</span></div><div><UiIcon name="check" /><span><strong>{inBasket}</strong>In your basket</span></div><div><UiIcon name="menu" /><span><strong>{remaining}</strong>Still to pick up</span></div></div>
      <div className="pt-shopping-layout">
        <section className="pt-panel pt-shopping-list-panel" aria-label="Your shopping ingredients">
          <div className="pt-panel-heading"><h2>Your ingredients</h2><span className="pt-count-badge">{remaining} to buy</span></div>
          <div className="pt-shopping-toolbar"><div className="pt-shopping-filters" role="group" aria-label="Filter shopping items">{(["all", "remaining", "basket"] as const).map(value => <button type="button" key={value} aria-pressed={filter === value} className={filter === value ? "is-active" : ""} onClick={() => setFilter(value)}>{value === "all" ? "All items" : value === "remaining" ? "To buy" : "In basket"}</button>)}</div><label className="pt-shopping-search"><span className="visually-hidden">Find an ingredient</span><input type="search" placeholder="Find an ingredient…" value={search} onChange={event => setSearch(event.target.value)} /></label></div>
          {(["plan", "custom"] as const).map(source => {
            const group = visible.filter(item => item.source === source);
            return group.length > 0 && <div className="pt-shopping-group" key={source}><h3>{source === "plan" ? "From your meal plan" : "Your additions"}<span>{group.length}</span></h3><ul>{group.map(renderItem)}</ul></div>;
          })}
          {!visible.length && <div className="pt-shopping-empty"><UiIcon name={remaining === 0 && items.length ? "check" : "bag"} size={38} /><h3>{search.trim() ? "No ingredients found" : !items.length ? "Start your shopping list" : filter === "remaining" ? "Everything is in your basket" : filter === "basket" ? "Your basket is waiting" : "Nothing to show"}</h3><p>{search.trim() ? "Try another name or clear your search." : !items.length ? "Add your own ingredients, or create a meal plan to fill your list." : filter === "remaining" ? "You’re ready to check out." : "Tick an ingredient when you put it in your basket."}</p></div>}
          <p className="pt-panel-footnote">Tick an ingredient when it’s in your basket. You can untick it at any time.</p>
        </section>
        <aside className="pt-shopping-aside" aria-label="Shopping tools">
          <section className="pt-panel pt-shopping-add"><div className="pt-panel-heading"><h2><UiIcon name="plus" size={21} />Add an ingredient</h2></div><p>Need something extra? Add it to your list.</p><form onSubmit={event => void addItem(event)}><label htmlFor="shopping-name">Ingredient<input ref={nameInput} id="shopping-name" required maxLength={120} value={name} disabled={disabled} placeholder="e.g. Apples" onChange={event => setName(event.target.value)} /></label><label htmlFor="shopping-quantity">Amount <span>(optional)</span><input id="shopping-quantity" maxLength={60} value={quantity} disabled={disabled} placeholder="e.g. 6 pieces or 2 packs" onChange={event => setQuantity(event.target.value)} /></label><button type="submit" className="pt-primary-button" disabled={disabled || !name.trim()}><UiIcon name="plus" size={17} />{busy === "add" ? "Adding…" : "Add to list"}</button></form></section>
          <section className="pt-panel"><div className="pt-panel-heading"><h2>Basket progress</h2></div><div className="pt-shopping-progress"><div className="pt-energy-ring" style={{ "--pt-ring-progress": `${progress * 3.6}deg` } as CSSProperties} role="img" aria-label={`${inBasket} of ${items.length} ingredients in your basket`}><div><strong>{progress}<span>%</span></strong><span>in your basket</span></div></div><div><strong>{inBasket} <span>/ {items.length}</span></strong><p>{remaining ? `${remaining} more to pick up` : items.length ? "Everything picked up" : "Add your first ingredient"}</p></div></div><p className="pt-panel-footnote">Your basket and additions are saved to your account.</p></section>
          <section className="pt-panel pt-shopping-plan-info"><div className="pt-panel-heading"><h2><UiIcon name="utensils" size={21} />{list.plan_id ? "From your weekly plan" : "Plan your week"}</h2></div><p>{list.plan_id ? "Meal-plan amounts cover all seven days. Pack sizes and prices are not included yet." : "Create a meal plan to automatically add the ingredients for your week. You can keep using your own list here."}</p>{list.plan_id && <p>Egg weights exclude shells; other ingredients use the edible portion. Liquids are weighed in grams.</p>}<Link to="/DietPlan" className="pt-panel-link">{list.plan_id ? "View meal plan" : "Create meal plan"}<UiIcon name="arrow" size={17} /></Link><p className="pt-panel-footnote">A new meal plan starts a fresh basket for its ingredients. Your additions stay until you remove them.</p></section>
        </aside>
      </div>
    </>}
  </main>;
}

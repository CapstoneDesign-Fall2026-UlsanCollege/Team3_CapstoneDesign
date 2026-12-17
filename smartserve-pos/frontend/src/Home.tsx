import { useRef, useState, type KeyboardEvent } from "react";
import heroPhoto from "./home-cafe.webp";
import "./home.css";

const workflows = [
  { id: "cafe", label: "Cafés" },
  { id: "retail", label: "Retail" },
  { id: "service", label: "Services" },
] as const;

export function Home() {
  const [workflow, setWorkflow] = useState<(typeof workflows)[number]["id"]>("cafe");
  const tabRefs = useRef<(HTMLButtonElement | null)[]>([]);

  function handleTabKey(event: KeyboardEvent<HTMLButtonElement>, index: number) {
    const last = workflows.length - 1;
    const nextIndex = ({
      ArrowLeft: index === 0 ? last : index - 1,
      ArrowRight: index === last ? 0 : index + 1,
      Home: 0,
      End: last,
    } as Record<string, number>)[event.key];

    if (nextIndex === undefined) return;
    event.preventDefault();
    setWorkflow(workflows[nextIndex].id);
    tabRefs.current[nextIndex]?.focus();
  }

  return (
    <div className="smartserve-landing" id="top">
      <a className="skip" href="#main-content">Skip to content</a>
      <header className="site-header">
        <div className="wrap masthead">
          <a className="brand" href="#top" aria-label="SmartServe POS home"><span className="brand-mark" aria-hidden="true">S</span><span>SmartServe<span className="brand-type">POS</span></span></a>
          <nav className="nav" aria-label="Site navigation">
            <a className="nav-product" href="#product">Product</a>
            <a className="nav-product" href="#workflows">Business types</a>
            <a href="/login">Sign in</a>
            <a className="button small" href="/register">Register</a>
          </nav>
        </div>
      </header>

      <main id="main-content">
        <section className="wrap hero" aria-labelledby="page-title">
          <div className="hero-copy">
            <p className="kicker">Point of sale for small businesses</p>
            <h1 id="page-title">Make the sale.<span>Know what’s left.</span></h1>
            <p>Take orders, update stock, and review daily sales in one workspace. Built for cafés, retail shops, and service businesses.</p>
            <div className="hero-actions">
              <a className="button" href="/register">Register your business <span aria-hidden="true">↗</span></a>
              <a className="text-link" href="#workflows">See how it works <span aria-hidden="true">↓</span></a>
            </div>
          </div>
          <figure className="hero-scene">
            <img src={heroPhoto} alt="A barista entering an order on a tablet at a café counter" width={1200} height={900} fetchPriority="high" />
            <figcaption>
              <div className="receipt-meta"><span>Sample sale</span><strong>₩9,000</strong></div>
              <div className="receipt-item">2 café lattes</div>
              <dl className="receipt-adjustments"><div><dt>Milk used</dt><dd>600 mL</dd></div><div><dt>Coffee beans used</dt><dd>38 g</dd></div></dl>
            </figcaption>
          </figure>
        </section>

        <section className="workflow-band" id="workflows" aria-labelledby="workflow-heading">
          <div className="wrap">
            <div className="section-head">
              <h2 id="workflow-heading">See what changes after checkout.</h2>
              <p>Choose a business type to see the records SmartServe updates with each completed sale.</p>
            </div>
            <div className="mode-tabs" role="tablist" aria-label="Business types">
              {workflows.map(({ id, label }, index) => (
                <button
                  key={id}
                  ref={element => { tabRefs.current[index] = element; }}
                  id={`tab-${id}`}
                  type="button"
                  role="tab"
                  aria-selected={workflow === id}
                  aria-controls={`mode-${id}`}
                  tabIndex={workflow === id ? 0 : -1}
                  onClick={() => setWorkflow(id)}
                  onKeyDown={event => handleTabKey(event, index)}
                >
                  {label}
                </button>
              ))}
            </div>
            <section className="mode-panel" id="mode-cafe" role="tabpanel" aria-labelledby="tab-cafe" tabIndex={0} hidden={workflow !== "cafe"}>
              <div className="mode-copy"><h3>Track what goes into every order.</h3><p>Link recipes to menu items. When a cashier completes a sale, SmartServe deducts the ingredients used.</p></div>
              <div className="demo"><div className="demo-head"><span>Sample café order</span><strong>₩9,000</strong></div><dl><div><dt>Order</dt><dd>2 café lattes</dd></div><div><dt>Milk</dt><dd>−600 mL</dd></div><div><dt>Coffee beans</dt><dd>−38 g</dd></div></dl></div>
            </section>
            <section className="mode-panel" id="mode-retail" role="tabpanel" aria-labelledby="tab-retail" tabIndex={0} hidden={workflow !== "retail"}>
              <div className="mode-copy"><h3>Keep shelf stock current.</h3><p>Ring up items from your catalog and see the remaining quantity after the sale.</p></div>
              <div className="demo"><div className="demo-head"><span>Sample retail sale</span><strong>₩19,000</strong></div><dl><div><dt>Item</dt><dd>Canvas tote</dd></div><div><dt>Quantity sold</dt><dd>1 unit</dd></div><div><dt>Units in stock</dt><dd>40 → 39</dd></div></dl></div>
            </section>
            <section className="mode-panel" id="mode-service" role="tabpanel" aria-labelledby="tab-service" tabIndex={0} hidden={workflow !== "service"}>
              <div className="mode-copy"><h3>Close the sale and the job.</h3><p>Connect a checkout to a linked job so the sale and work status stay together.</p></div>
              <div className="demo"><div className="demo-head"><span>Sample service job</span><strong>Repair</strong></div><dl><div><dt>Linked work</dt><dd>Screen replacement</dd></div><div><dt>Checkout</dt><dd>Recorded</dd></div><div><dt>Job status</dt><dd>Completed</dd></div></dl></div>
            </section>
          </div>
        </section>

        <section className="wrap detail" id="product" aria-labelledby="product-heading">
          <h2 id="product-heading">From the counter to the daily close.</h2>
          <ul className="detail-list">
            <li><h3>Checkout</h3><p>Find catalog items, manage open orders, and issue receipts.</p></li>
            <li><h3>Inventory</h3><p>See products and ingredients on hand and spot low-stock items.</p></li>
            <li><h3>Sales reports</h3><p>Review recorded orders, sales totals, and payment methods by day.</p></li>
          </ul>
        </section>

        <section className="wrap setup" aria-labelledby="setup-heading">
          <div>
            <h2 id="setup-heading">Set up your workspace.</h2>
            <div className="setup-actions"><a className="button" href="/register">Register <span aria-hidden="true">↗</span></a><a className="text-link" href="/login">Sign in</a></div>
          </div>
          <ol>
            <li><div><strong>Verify your email</strong><p>Start registration and confirm your email address.</p></div></li>
            <li><div><strong>Choose your business type</strong><p>Pick the workflows your team uses at the counter.</p></div></li>
            <li><div><strong>Add items and try checkout</strong><p>Start with your catalog and run a simulated sale.</p></div></li>
          </ol>
        </section>
      </main>

      <footer className="site-footer">
        <div className="wrap"><a className="brand footer-brand" href="#top"><span className="brand-mark" aria-hidden="true">S</span>SmartServe POS</a><nav className="footer-nav" aria-label="Footer navigation"><a className="text-link" href="#product">Product</a><a className="text-link" href="/login">Sign in</a></nav></div>
      </footer>

    </div>
  );
}

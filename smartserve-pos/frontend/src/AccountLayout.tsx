import type { ReactNode } from "react";
import "./account-entry.css";

type EntryPage = "login" | "register";

export function AccountLayout({ children, page }: { children: ReactNode; page?: EntryPage }) {
  return (
    <div className="account-entry">
      <header className="account-entry-header">
        <a className="account-entry-brand" href="/" aria-label="SmartServe POS home">
          <span className="account-entry-mark" aria-hidden="true">S</span>
          <span>SmartServe <small>POS</small></span>
        </a>
      </header>
      <div className="account-entry-grid">
        <main className="account-entry-main">
          <section className="auth-card" aria-label="SmartServe account access">
            {page && (
              <nav className="account-entry-nav" aria-label="Account access">
                <a href="/login" aria-current={page === "login" ? "page" : undefined}>Sign in</a>
                <a href="/register" aria-current={page === "register" ? "page" : undefined}>Register</a>
              </nav>
            )}
            {children}
          </section>
        </main>
        <aside className="account-entry-story" aria-labelledby="account-entry-story-title">
          <div className="account-entry-story-inner">
            <p className="account-entry-kicker">Cafés · Retail · Services</p>
            <h2 id="account-entry-story-title">Checkout that updates stock.</h2>
            <p className="account-entry-description">Ring up a sale and SmartServe tracks what you used.</p>
            <figure className="account-entry-sale">
              <figcaption><span>Sample sale</span><strong>₩9,000</strong></figcaption>
              <p>2 café lattes</p>
              <dl>
                <div><dt>Milk used</dt><dd>600 mL</dd></div>
                <div><dt>Coffee beans used</dt><dd>38 g</dd></div>
              </dl>
            </figure>
          </div>
        </aside>
      </div>
    </div>
  );
}

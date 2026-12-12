import { useState, type FormEvent } from "react";
import { GENESYS_REGIONS } from "@mazzitx-ops/genesys-cloud/core";
import type { GenesysAuthConfig } from "../lib/genesysService";

interface LoginViewProps {
  initialConfig: GenesysAuthConfig;
  authError: string | null;
  isAuthenticating: boolean;
  onLoginPKCE: (config: GenesysAuthConfig) => void;
  onStartDemo: () => void;
}

const REGION_ENTRIES = Object.values(GENESYS_REGIONS);

export function LoginView({
  initialConfig,
  authError,
  isAuthenticating,
  onLoginPKCE,
  onStartDemo,
}: LoginViewProps) {
  const [region, setRegion] = useState<string>(String(initialConfig.region));
  const [clientId, setClientId] = useState<string>(initialConfig.clientId);
  const [redirectUri, setRedirectUri] = useState<string>(initialConfig.redirectUri);

  const handleSubmit = (event: FormEvent<HTMLFormElement>) => {
    event.preventDefault();
    if (!clientId.trim()) return;
    onLoginPKCE({
      region: region.trim(),
      clientId: clientId.trim(),
      redirectUri: redirectUri.trim() || `${window.location.origin}${window.location.pathname}`,
      scopes: initialConfig.scopes,
    });
  };

  return (
    <main className="login-page">
      <section className="login-card" aria-labelledby="login-heading">
        <div className="login-header">
          <div className="brand-mark" aria-hidden="true">
            GC
          </div>
          <div>
            <h1 id="login-heading" className="login-title">
              Genesys Cloud Analytics
            </h1>
          </div>
        </div>

        <p className="login-copy">
          Sign in with OAuth 2.0 PKCE to inspect conversation analytics and agent presence details
          directly from your Genesys Cloud organization.
        </p>

        {authError && (
          <div id="auth-error-alert" className="alert alert-error" role="alert" style={{ marginBottom: 18 }}>
            <span>{authError}</span>
          </div>
        )}

        <form className="login-form" onSubmit={handleSubmit}>
          <div>
            <label className="field-label" htmlFor="genesys-region">
              Genesys Cloud Region
            </label>
            <select
              id="genesys-region"
              className="select"
              value={region}
              onChange={(e) => setRegion(e.target.value)}
            >
              {REGION_ENTRIES.map((entry) => (
                <option key={entry.key} value={entry.key}>
                  {entry.key} — {entry.domain}
                </option>
              ))}
            </select>
          </div>

          <div>
            <label className="field-label" htmlFor="genesys-client-id">
              OAuth Client ID (PKCE)
            </label>
            <input
              id="genesys-client-id"
              className="input mono"
              type="text"
              placeholder="xxxxxxxx-xxxx-xxxx-xxxx-xxxxxxxxxxxx"
              value={clientId}
              onChange={(e) => setClientId(e.target.value)}
              autoComplete="off"
              required
            />
          </div>

          <div>
            <label className="field-label" htmlFor="genesys-redirect-uri">
              Authorized Redirect URI
            </label>
            <input
              id="genesys-redirect-uri"
              className="input mono"
              type="url"
              value={redirectUri}
              onChange={(e) => setRedirectUri(e.target.value)}
              required
            />
          </div>

          <div className="login-actions">
            <button
              id="btn-login-pkce"
              type="submit"
              className="btn btn-primary"
              disabled={isAuthenticating || !clientId.trim()}
            >
              {isAuthenticating ? "Authenticating…" : "Sign in with Genesys Cloud (PKCE)"}
            </button>

            <div className="login-divider">or</div>

            <button
              id="btn-demo-preview"
              type="button"
              className="btn btn-secondary"
              onClick={onStartDemo}
              disabled={isAuthenticating}
            >
              Preview with Sample Data
            </button>
          </div>
        </form>

        <div className="login-hint">
          Uses <code>loginPKCEGrant</code> from <code>@mazzitx-ops/genesys-cloud</code> with scopes{" "}
          <code>{initialConfig.scopes.join(" ")}</code>. Configure the Redirect URI above on a
          Genesys Cloud <strong>Code Authorization (PKCE)</strong> OAuth client, or set{" "}
          <code>VITE_GENESYS_CLIENT_ID</code> in <code>.env</code>.
        </div>
      </section>
    </main>
  );
}

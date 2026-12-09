
import React, { useState } from "react";
import {
  createUserWithEmailAndPassword,
  signInWithEmailAndPassword,
  updateProfile,
  GoogleAuthProvider,
  signInWithRedirect
} from "firebase/auth";

import { auth, firebaseReady } from "../lib/firebase";

import {
  ArrowRight,
  Mail,
  LockKeyhole,
  UserRound
} from "lucide-react";

export default function Auth({ onClose }) {
  const [mode, setMode] = useState("login");
  const [name, setName] = useState("");
  const [email, setEmail] = useState("");
  const [password, setPassword] = useState("");
  const [error, setError] = useState("");
  const [busy, setBusy] = useState(false);

  // Handle the result when Google redirects back to the website.
  

  // Email and password authentication
  async function submit(e) {
    e.preventDefault();
    setError("");

    if (!firebaseReady) {
      setError("Configure Firebase in frontend/.env and restart the app.");
      return;
    }

    setBusy(true);

    try {
      if (mode === "signup") {
        const c = await createUserWithEmailAndPassword(
          auth,
          email,
          password
        );

        await updateProfile(c.user, {
          displayName: name
        });
      } else {
        await signInWithEmailAndPassword(
          auth,
          email,
          password
        );
      }

      onClose();
    } catch (e) {
      setError(e.message.replace("Firebase: ", ""));
    } finally {
      setBusy(false);
    }
  }

  // Google authentication using redirect
  async function googleSignIn() {
    setError("");

    if (!firebaseReady) {
      setError("Configure Firebase in frontend/.env and restart the app.");
      return;
    }

    try {
      setBusy(true);

      const provider = new GoogleAuthProvider();

      provider.setCustomParameters({
        prompt: "select_account"
      });

      await signInWithRedirect(auth, provider);

    } catch (e) {
      console.error("Google sign-in error:", e);
      setError(e.message.replace("Firebase: ", ""));
      setBusy(false);
    }
  }

  return (
    <div
      className="modal-backdrop"
      onMouseDown={(e) =>
        e.target === e.currentTarget && onClose()
      }
    >
      <section className="auth-modal">

        <button
          className="modal-close"
          onClick={onClose}
          type="button"
        >
          ×
        </button>

        <div className="eyebrow">
          VOID CLUB CONNECT
        </div>

        <h2>
          {mode === "login"
            ? "Welcome back."
            : "Find your community."}
        </h2>

        <p className="muted">
          Sign in to save clubs and manage your campus profile.
        </p>

        <form className="stack-form" onSubmit={submit}>

          {mode === "signup" && (
            <label>
              <span>Your name</span>

              <div className="input-wrap">
                <UserRound />

                <input
                  required
                  value={name}
                  onChange={(e) => setName(e.target.value)}
                  placeholder="Your name"
                />
              </div>
            </label>
          )}

          <label>
            <span>Email address</span>

            <div className="input-wrap">
              <Mail />

              <input
                type="email"
                required
                value={email}
                onChange={(e) => setEmail(e.target.value)}
                placeholder="you@example.com"
              />
            </div>
          </label>

          <label>
            <span>Password</span>

            <div className="input-wrap">
              <LockKeyhole />

              <input
                type="password"
                minLength={6}
                required
                value={password}
                onChange={(e) => setPassword(e.target.value)}
                placeholder="At least 6 characters"
              />
            </div>
          </label>

          {error && (
            <p className="form-error">
              {error}
            </p>
          )}

          <button
            className="primary-button full"
            disabled={busy}
            type="submit"
          >
            {busy
              ? "Please wait…"
              : mode === "login"
              ? "Sign in"
              : "Create account"}

            <ArrowRight size={16} />
          </button>

        </form>

        <div className="auth-divider">
          <span>OR</span>
        </div>

        <button
          type="button"
          className="google-button full"
          onClick={googleSignIn}
          disabled={busy}
        >
          <svg
            className="google-logo"
            viewBox="0 0 48 48"
            aria-hidden="true"
          >
            <path
              fill="#EA4335"
              d="M24 9.5c3.54 0 6.71 1.22 9.21 3.6l6.85-6.85C35.9 2.38 30.47 0 24 0 14.62 0 6.51 5.38 2.56 13.22l7.98 6.19C12.43 13.72 17.74 9.5 24 9.5z"
            />

            <path
              fill="#4285F4"
              d="M46.98 24.55c0-1.57-.15-3.09-.38-4.55H24v9.02h12.94c-.58 2.96-2.26 5.48-4.74 7.18l7.73 6C44.43 37.96 46.98 31.92 46.98 24.55z"
            />

            <path
              fill="#FBBC05"
              d="M10.53 28.59a14.4 14.4 0 0 1 0-9.18l-7.98-6.19a24 24 0 0 0 0 21.56l7.98-6.19z"
            />

            <path
              fill="#34A853"
              d="M24 48c6.48 0 11.93-2.13 15.91-5.8l-7.73-6c-2.14 1.45-4.87 2.3-8.18 2.3-6.26 0-11.57-4.22-13.46-9.91l-7.98 6.19C6.51 42.62 14.62 48 24 48z"
            />
          </svg>

          <span>Continue with Google</span>
        </button>

        <p className="auth-switch">
          {mode === "login"
            ? "New here?"
            : "Already registered?"}

          <button
            type="button"
            onClick={() => {
              setMode(mode === "login" ? "signup" : "login");
              setError("");
            }}
          >
            {mode === "login"
              ? "Create account"
              : "Sign in"}
          </button>
        </p>

      </section>
    </div>
  );
}

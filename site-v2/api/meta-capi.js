/**
 * Vercel serverless function: Meta Conversions API relay.
 *
 * The browser fires the Meta Pixel event AND posts here with the SAME event_id, so Meta
 * deduplicates the pair. Only called by main.js when the visitor has accepted cookies.
 *
 * Required env vars (Vercel → Project → Settings → Environment Variables):
 *   META_PIXEL_ID            Pixel / dataset ID (same as META_PIXEL_ID in site.config.json)
 *   META_CAPI_ACCESS_TOKEN   System-user access token with ads_management for the pixel
 * Optional:
 *   META_TEST_EVENT_CODE     e.g. TEST12345, from Events Manager → Test Events (remove after QA)
 *   META_GRAPH_VERSION       defaults to v21.0
 *   ALLOWED_ORIGINS          comma-separated, defaults to https://tagthosegtm.vercel.app
 *
 * Request (JSON): { event_name: "Lead"|"Schedule", event_id, event_source_url, em (sha256 of
 * lowercased email, hashed in the browser), fbp, fbc, consent: "granted" }
 */
const ALLOWED_EVENTS = new Set(["Lead", "Schedule"]);
const HEX64 = /^[a-f0-9]{64}$/;

module.exports = async function handler(req, res) {
  if (req.method !== "POST") { res.setHeader("Allow", "POST"); return res.status(405).json({ ok: false }); }

  const allowed = (process.env.ALLOWED_ORIGINS || "https://tagthosegtm.vercel.app").split(",").map((s) => s.trim());
  const origin = req.headers.origin || "";
  if (origin && !allowed.includes(origin)) return res.status(403).json({ ok: false, error: "origin" });

  const pixel = process.env.META_PIXEL_ID;
  const token = process.env.META_CAPI_ACCESS_TOKEN;
  if (!pixel || !token) return res.status(202).json({ ok: false, skipped: "not_configured" });

  let body = req.body || {};
  if (typeof body === "string") { try { body = JSON.parse(body); } catch (e) { body = {}; } }
  if (body.consent !== "granted") return res.status(202).json({ ok: false, skipped: "no_consent" });
  if (!ALLOWED_EVENTS.has(body.event_name) || !body.event_id) return res.status(400).json({ ok: false, error: "bad_event" });

  const ip = String(req.headers["x-forwarded-for"] || "").split(",")[0].trim();
  const user_data = { client_ip_address: ip || undefined, client_user_agent: req.headers["user-agent"] || undefined };
  if (HEX64.test(String(body.em || ""))) user_data.em = [body.em];
  if (body.fbp) user_data.fbp = String(body.fbp).slice(0, 200);
  if (body.fbc) user_data.fbc = String(body.fbc).slice(0, 300);

  const payload = {
    data: [{
      event_name: body.event_name,
      event_time: Math.floor(Date.now() / 1000),
      event_id: String(body.event_id).slice(0, 100),
      action_source: "website",
      event_source_url: String(body.event_source_url || "").slice(0, 500) || undefined,
      user_data,
    }],
  };
  if (process.env.META_TEST_EVENT_CODE) payload.test_event_code = process.env.META_TEST_EVENT_CODE;

  const v = process.env.META_GRAPH_VERSION || "v21.0";
  try {
    const r = await fetch(`https://graph.facebook.com/${v}/${encodeURIComponent(pixel)}/events?access_token=${encodeURIComponent(token)}`, {
      method: "POST", headers: { "Content-Type": "application/json" }, body: JSON.stringify(payload),
    });
    const out = await r.json().catch(() => ({}));
    return res.status(r.ok ? 200 : 502).json({ ok: r.ok, events_received: out.events_received, fbtrace_id: out.fbtrace_id });
  } catch (err) {
    return res.status(502).json({ ok: false, error: "upstream" });
  }
};

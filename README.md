# Car oil website (working name: Aurum)

A motor oil shop website for UK drivers. Dark and cinematic, built for iPhone first.

**Preview:** https://claude.ai/artifact/7pDjuWRpvYwLkbgNEqpiAi (Claude artifact, private until shared)

## What's in it

- **Scroll hero:** a 10-second video of oil pouring into an engine, played frame by frame as you scroll. Four steps: Open, Pour, Flow, Protect.
- **The range:** 8 synthetic oils with grade and car-make filters. Each bottle fills with oil as it comes into view.
- **Product pages:** an open bottle pours down the page. Each ingredient lights up as the oil reaches it. Then the label specs, pack sizes and similar oils.
- **Basket:** add, change quantities, subtotal. Checkout is not connected yet.
- **Enquiries:** reg plate, car, topic, oil and message. Not connected to email yet.

## Files

| Path | What it is |
| --- | --- |
| `index.html` | The whole site in one standalone page (styles, product data, scripts) |
| `hd/` | 241 hero frames, AVIF, 1170px wide (~5.8 MB) |
| `frames/` | Same frames as WebP, for iOS 15 and older (~9.6 MB) |
| `data/oils.json` | The 8 oils: specs, approvals, example prices, colours |
| `data/research.md` | Where each spec came from |
| `source/hero.mp4` | Original hero video (Higgsfield, Kling 3.0 Pro, 1080x1920) |
| `tools/make-frames.sh` | Rebuilds the frames from a new video |
| `tools/artifact-page.py` | Prints the page in the shape the Claude artifact preview needs |

## Not done yet

- Real prices and stock (all prices are examples)
- Product photos from a supplier (bottles are drawn in each brand's colours, no logos)
- Payments (Stripe or Shopify) and enquiry emails
- A brand name (Aurum is a placeholder)
- Hosting on its own domain

## Put it online

It's a plain static site: no build step. On Vercel: Add New → Project → import this repo → Framework preset "Other" → Deploy.
The repo can stay private; the website it deploys is public.

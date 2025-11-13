# stats_newsletter.py  (drop-in file, reuse existing helpers)
from flask import Blueprint, request, jsonify, g
import httpx
import os

bp = Blueprint("stats_newsletter", __name__, url_prefix="/newsletter")

def mailchimp_post(path, json):
    payload = request.get_json(silent=True) or {}
    url = f"https://{payload.get('DC')}.api.mailchimp.com/3.0{path}"
    return httpx.post(
        url,
        json=json,
        headers={"Authorization": f"Bearer {payload.get('MAILCHIMP_KEY')}"},
        timeout=10
    )

def already_subscribed_std(email: str) -> bool:
    try:
        payload = request.get_json(silent=True) or {}
        # /newsletter/subscriber/list returns {"subscribed":bool}
        r = httpx.get(
            f"http://analytics.internal/newsletter/subscriber/list",
            params={"email": email, "list_id": payload.get("STD_LIST_ID")},
            timeout=3
        )
        return r.json().get("subscribed", False)
    except Exception:
        return False

@bp.route("/stats/subscribe", methods=["POST"])
def subscribe_stats():
    payload = request.get_json(silent=True) or {}
    email = payload.get("email")
    if not email:
        return jsonify(error="email required"), 400

    # check standard newsletter status
    std_status = already_subscribed_std(email)

    # subscribe to stats list (upsert = subscribed)
    mailchimp_post(
        f"/lists/{payload.get('STATS_LIST_ID')}/members",
        {
            "email_address": email,
            "status": "subscribed",
            "merge_fields": {"SOURCE": "token-usage-panel"}
        }
    ).raise_for_status()

    return jsonify(
        subscribed_stats=True,
        subscribed_standard=std_status,
        list_id=payload.get("STATS_LIST_ID")
    )

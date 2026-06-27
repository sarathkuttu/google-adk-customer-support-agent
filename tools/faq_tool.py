from google.adk.tools import FunctionTool

FAQ_DATA = {
    "reset password":
        "Click the 'Forgot Password' link on the login page and follow the instructions.",

    "upgrade subscription":
        "Go to Account Settings > Subscription and select Upgrade Plan.",

    "business hours":
        "Our business hours are Monday to Friday, 9 AM to 6 PM.",

    "contact support":
        "You can contact support at support@company.com.",

    "cancel subscription":
        "Go to Account Settings > Subscription > Cancel Subscription."
}


def search_faq(question: str) -> str:

    question = question.lower()

    if "reset" in question and "password" in question:
        return FAQ_DATA["reset password"]

    if "upgrade" in question and "subscription" in question:
        return FAQ_DATA["upgrade subscription"]

    if "business" in question and "hours" in question:
        return FAQ_DATA["business hours"]

    if "contact" in question and "support" in question:
        return FAQ_DATA["contact support"]

    if "cancel" in question and "subscription" in question:
        return FAQ_DATA["cancel subscription"]

    return "NO_FAQ_FOUND"


faq_tool = FunctionTool(search_faq)
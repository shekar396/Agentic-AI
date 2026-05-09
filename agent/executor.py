from tools.file_tools import get_file_status
from tools.usage_tools import get_account_usage
from tools.diagnostics_tools import explain_missing_usage
from agent.param_extractor import extract_date, extract_account


def execute_action(action, user_question, state):
    # Extract parameters from current user input
    date = extract_date(user_question)
    account = extract_account(user_question)

    # Store extracted params
    state.set_param("date", date)
    state.set_param("account", account)

    # ---------- ACCOUNT USAGE ----------
    if action == "ACCOUNT_USAGE":
        state.pending_action = action

        if not state.get_param("account"):
            return {"followup": "Which account are you asking about?"}

        if not state.get_param("date"):
            return {"followup": "For which date do you want the usage?"}

        # All required info collected
        result = get_account_usage(
            state.get_param("account"),
            state.get_param("date")
        )
        state.clear()
        return result

    # ---------- FILE STATUS ----------
    if action == "FILE_STATUS":
        state.pending_action = action

        if not state.get_param("date"):
            return {"followup": "For which date should I check the file status?"}

        result = get_file_status("ClientA", state.get_param("date"))
        state.clear()
        return result

    # ---------- DIAGNOSTICS ----------
    if action == "DIAGNOSTICS":
        state.pending_action = action

        if not state.get_param("date"):
            return {"followup": "Which date are you referring to?"}

        result = explain_missing_usage(state.get_param("date"))
        state.clear()
        return result

    return {"message": "I am not sure how to handle that request."}
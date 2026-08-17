---
style: plain
---

## <module>#import:django.contrib.auth {lead}
Avoid shadowing the login() and logout() views below.

## deprecate_current_app {doc}

    Handle deprecation of the current_app parameter of the views.
    

## LoginView {doc}

    Displays the login form and handles the login action.
    

## LoginView.get_success_url {doc}
Ensure the user-originating redirection URL is safe.

## LoginView.form_valid {doc}
Security check complete. Log the user in.

## LogoutView {doc}

    Logs out the user and displays 'You are logged out' message.
    

## LogoutView.dispatch#if:next_page/return {lead}
Redirect to this page until the session has been cleared.

## LogoutView.get_next_page#if:self.redirect_field_name in self.request.POST or self.redirect_field_name in self.request.GET/if:not url_is_safe {lead}
Security check -- Ensure the user-originating redirection URL is
safe.

## logout_then_login {doc}

    Logs out the user if they are logged in. Then redirects to the log-in page.
    

## redirect_to_login {doc}

    Redirects the user to the login page, passing the given 'next' page
    

## password_reset#decorator:deprecate_current_app {lead}
4 views for password reset:
- password_reset sends the mail
- password_reset_done shows a success message for the above
- password_reset_confirm checks the link the user clicked and
  prompts for a new password
- password_reset_complete shows a success message for the above

## password_reset_confirm#decorator:sensitive_post_parameters {lead}
Doesn't need csrf_protect since no-one can guess the URL

## password_reset_confirm {doc}

    View that checks the hash in a password reset link and presents a
    form for entering a new password.
    

## password_reset_confirm#assert:uidb64 is not None and token is not None {trail}
checked by URLconf

## password_reset_confirm#try/assign:uid {lead}
urlsafe_base64_decode() decodes to bytestring on Python 3

## PasswordContextMixin {lead}
Class-based password reset views
- PasswordResetView sends the mail
- PasswordResetDoneView shows a success message for the above
- PasswordResetConfirmView checks the link the user clicked and
  prompts for a new password
- PasswordResetCompleteView shows a success message for the above

## PasswordResetConfirmView.get_user#try/assign:uid {lead}
urlsafe_base64_decode() decodes to bytestring on Python 3

## password_change#if:request.method == "POST"/if:form.is_valid()/call:update_session_auth_hash {lead}
Updating the password logs out all other sessions for the user
except the current one.

## PasswordChangeView.form_valid#call:update_session_auth_hash {lead}
Updating the password logs out all other sessions for the user
except the current one.

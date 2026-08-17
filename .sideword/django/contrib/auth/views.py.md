---
style: plain
---

## <module>#import:django.contrib.auth {lead}
Avoid shadowing the login() and logout() views below.

## LoginView {doc}

    Display the login form and handle the login action.
    

## LoginView.get_redirect_url {doc}
Return the user-originating redirect URL if it's safe.

## LoginView.get_default_redirect_url {doc}
Return the default redirect URL.

## LoginView.form_valid {doc}
Security check complete. Log the user in.

## LogoutView {doc}

    Log out the user and display the 'You are logged out' message.
    

## LogoutView.dispatch#if:next_page/return {lead}
Redirect to this page until the session has been cleared.

## LogoutView.post {doc}
Logout may be done via POST.

## LogoutView.get_next_page#if:self.redirect_field_name in self.request.POST or self.redirect_field_name in self.request.GET/if:not url_is_safe {lead}
Security check -- Ensure the user-originating redirection URL is
safe.

## logout_then_login {doc}

    Log out the user if they are logged in. Then redirect to the login page.
    

## redirect_to_login {doc}

    Redirect the user to the login page, passing the given 'next' page.
    

## PasswordContextMixin {lead}
Class-based password reset views
- PasswordResetView sends the mail
- PasswordResetDoneView shows a success message for the above
- PasswordResetConfirmView checks the link the user clicked and
  prompts for a new password
- PasswordResetCompleteView shows a success message for the above

## PasswordResetConfirmView.dispatch#if:self.user is not None/if:token == self.reset_url_token/if:self.token_generator.check_token(self.user, session_token)/assign:self.validlink {lead}
If the token is valid, display the password reset form.

## PasswordResetConfirmView.dispatch#if:self.user is not None/if:token == self.reset_url_token/else/if:self.token_generator.check_token(self.user, token)/assign:self.request.session[INTERNAL_RESET_SESSION_TOKEN] {lead}
Store the token in the session and redirect to the
password reset form at a URL without the token. That
avoids the possibility of leaking the token in the
HTTP Referer header.

## PasswordResetConfirmView.dispatch#return {lead}
Display the "Password reset unsuccessful" page.

## PasswordResetConfirmView.get_user#try/assign:uid {lead}
urlsafe_base64_decode() decodes to bytestring

## PasswordChangeView.form_valid#call:update_session_auth_hash {lead}
Updating the password logs out all other sessions for the user
except the current one.

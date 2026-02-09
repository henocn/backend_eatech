"""
Utilitaires pour la génération des emails formatés avec style HTML
"""


def get_cart_confirmation_email(client_name, cart_id):
    """
    Génère le sujet et le contenu HTML d'un email de confirmation de panier.
    
    Args:
        client_name (str): Le nom du client
        cart_id (int): L'ID du panier
    
    Returns:
        tuple: (subject, html_message)
    """
    
    subject = "Confirmation de votre panier - GoldenStudio"
    
    html_message = f"""
    <!DOCTYPE html>
    <html lang="fr">
    <head>
        <meta charset="UTF-8">
        <meta name="viewport" content="width=device-width, initial-scale=1.0">
        <style>
            * {{
                margin: 0;
                padding: 0;
                box-sizing: border-box;
            }}
            body {{
                font-family: 'Segoe UI', Tahoma, Geneva, Verdana, sans-serif;
                background-color: #f8f8f8;
                line-height: 1.6;
                color: #333;
            }}
            .wrapper {{
                background-color: #f8f8f8;
                padding: 30px 0;
            }}
            .container {{
                max-width: 600px;
                margin: 0 auto;
                background-color: #ffffff;
                border-top: 4px solid #ff8c00;
            }}
            .header {{
                background-color: #ffffff;
                padding: 40px 30px;
                text-align: center;
                border-bottom: 1px solid #efefef;
            }}
            .header-title {{
                font-size: 24px;
                font-weight: 700;
                color: #1a1a1a;
                letter-spacing: -0.5px;
            }}
            .header-subtitle {{
                font-size: 14px;
                color: #ff8c00;
                margin-top: 5px;
                font-weight: 600;
            }}
            .content {{
                padding: 40px 30px;
            }}
            .greeting {{
                font-size: 16px;
                color: #1a1a1a;
                margin-bottom: 25px;
                line-height: 1.8;
            }}
            .greeting-name {{
                font-weight: 700;
                color: #ff8c00;
            }}
            .message-box {{
                background-color: #fff5f0;
                border-left: 4px solid #ff8c00;
                padding: 20px;
                margin: 30px 0;
                border-radius: 2px;
            }}
            .message-box p {{
                color: #333;
                font-size: 15px;
                line-height: 1.8;
                margin: 0;
            }}
            .info-section {{
                margin: 35px 0;
                padding: 20px;
                background-color: #fafafa;
                border: 1px solid #efefef;
            }}
            .info-label {{
                font-size: 13px;
                color: #666;
                text-transform: uppercase;
                letter-spacing: 1px;
                font-weight: 700;
                margin-bottom: 15px;
            }}
            .info-row {{
                display: flex;
                justify-content: space-between;
                padding: 12px 0;
                border-bottom: 1px solid #efefef;
            }}
            .info-row:last-child {{
                border-bottom: none;
            }}
            .info-key {{
                color: #666;
                font-size: 14px;
                font-weight: 500;
            }}
            .info-value {{
                color: #ff8c00;
                font-size: 14px;
                font-weight: 700;
            }}
            .action-section {{
                margin: 35px 0;
                text-align: center;
            }}
            .cta-button {{
                display: inline-block;
                background-color: #ff8c00;
                color: #ffffff;
                padding: 15px 45px;
                text-decoration: none;
                border-radius: 2px;
                font-weight: 700;
                font-size: 15px;
                letter-spacing: 0.5px;
                transition: all 0.3s ease;
                border: 2px solid #ff8c00;
            }}
            .cta-button:hover {{
                background-color: #e67e00;
                border-color: #e67e00;
            }}
            .next-steps {{
                background-color: #fafafa;
                padding: 20px;
                margin: 30px 0;
                border-radius: 2px;
            }}
            .steps-title {{
                font-size: 14px;
                font-weight: 700;
                color: #1a1a1a;
                text-transform: uppercase;
                letter-spacing: 1px;
                margin-bottom: 15px;
            }}
            .step {{
                margin: 12px 0;
                padding-left: 25px;
                position: relative;
                font-size: 14px;
                color: #333;
                line-height: 1.6;
            }}
            .step:before {{
                content: '';
                position: absolute;
                left: 0;
                top: 3px;
                width: 8px;
                height: 8px;
                background-color: #ff8c00;
                border-radius: 50%;
            }}
            .divider {{
                height: 1px;
                background-color: #efefef;
                margin: 30px 0;
            }}
            .footer {{
                background-color: #f5f5f5;
                padding: 30px;
                text-align: center;
                border-top: 1px solid #efefef;
                font-size: 12px;
                color: #666;
                line-height: 1.8;
            }}
            .footer-title {{
                font-weight: 700;
                color: #1a1a1a;
                margin-bottom: 10px;
                font-size: 14px;
            }}
            .footer-links {{
                margin: 15px 0;
            }}
            .footer-links a {{
                color: #ff8c00;
                text-decoration: none;
                margin: 0 10px;
                font-weight: 600;
            }}
            .footer-links a:hover {{
                text-decoration: underline;
            }}
            .copyright {{
                color: #999;
                margin-top: 15px;
                font-size: 11px;
            }}
        </style>
    </head>
    <body>
        <div class="wrapper">
            <div class="container">
                <div class="header">
                    <div class="header-title">GoldenStudio</div>
                    <div class="header-subtitle">Votre Studio Photographique</div>
                </div>
                
                <div class="content">
                    <div class="greeting">
                        Chère <span class="greeting-name">{client_name}</span>,
                    </div>
                    
                    <div class="message-box">
                        <p>Nous avons le plaisir de vous confirmer que votre panier a été validé avec succès. Vous êtes à une étape de finaliser votre réservation de session photographique chez GoldenStudio.</p>
                    </div>
                    
                    <p style="color: #333; font-size: 15px; line-height: 1.8; margin: 20px 0;">
                        Nous vous remercions de votre confiance. Procédez dès maintenant au paiement pour sécuriser votre créneau de réservation et profiter de nos services professionnels.
                    </p>
                    
                    <div class="info-section">
                        <div class="info-label">Détails de votre panier</div>
                        <div class="info-row">
                            <span class="info-key">Numéro de panier</span>
                            <span class="info-value">#GS-{cart_id:06d}</span>
                        </div>
                        <div class="info-row">
                            <span class="info-key">Statut</span>
                            <span class="info-value">Confirmé</span>
                        </div>
                    </div>
                    
                    <div class="action-section">
                        <a href="https://goldenstudio-eatech.cloud/cart" class="cta-button">Finaliser mon Paiement</a>
                    </div>
                    
                    <div class="next-steps">
                        <div class="steps-title">Prochaines étapes</div>
                        <div class="step">Vérifiez les détails de votre réservation</div>
                        <div class="step">Procédez au paiement sécurisé</div>
                        <div class="step">Recevez votre confirmation définitive par email</div>
                        <div class="step">Préparez-vous pour votre session photo</div>
                    </div>
                    
                    <div class="divider"></div>
                    
                    <p style="color: #666; font-size: 13px; line-height: 1.8; margin: 20px 0;">
                        Si vous rencontrez des difficultés lors du paiement ou avez des questions concernant votre réservation, notre équipe de support est à votre disposition pour vous assister.
                    </p>
                </div>
                
                <div class="footer">
                    <div class="footer-title">GoldenStudio</div>
                    <p>Votre partenaire pour des sessions photographiques professionnelles</p>
                    
                    <div class="footer-links">
                        <a href="https://goldenstudio.com">Notre Site</a>
                        <a href="mailto:support@goldenstudio.com">Support</a>
                        <a href="https://goldenstudio.com/contact">Contact</a>
                    </div>
                    
                    <div class="copyright">
                        © 2026 GoldenStudio. Tous droits réservés.
                    </div>
                </div>
            </div>
        </div>
    </body>
    </html>
    """
    
    return subject, html_message


def get_password_reset_email(user_email, reset_code):
    """
    Génère le sujet et le contenu HTML d'un email de réinitialisation de mot de passe.
    
    Args:
        user_email (str): L'email de l'utilisateur
        reset_code (str): Le code de réinitialisation à 6 chiffres
    
    Returns:
        tuple: (subject, html_message)
    """
    
    subject = "Réinitialiser votre mot de passe - GoldenStudio"
    
    html_message = f"""
    <!DOCTYPE html>
    <html lang="fr">
    <head>
        <meta charset="UTF-8">
        <meta name="viewport" content="width=device-width, initial-scale=1.0">
        <style>
            * {{
                margin: 0;
                padding: 0;
                box-sizing: border-box;
            }}
            body {{
                font-family: 'Segoe UI', Tahoma, Geneva, Verdana, sans-serif;
                background-color: #f8f8f8;
                line-height: 1.6;
                color: #333;
            }}
            .wrapper {{
                background-color: #f8f8f8;
                padding: 30px 0;
            }}
            .container {{
                max-width: 600px;
                margin: 0 auto;
                background-color: #ffffff;
                border-top: 4px solid #ff8c00;
            }}
            .header {{
                background-color: #ffffff;
                padding: 40px 30px;
                text-align: center;
                border-bottom: 1px solid #efefef;
            }}
            .header-title {{
                font-size: 24px;
                font-weight: 700;
                color: #1a1a1a;
                letter-spacing: -0.5px;
            }}
            .header-subtitle {{
                font-size: 14px;
                color: #ff8c00;
                margin-top: 5px;
                font-weight: 600;
            }}
            .content {{
                padding: 40px 30px;
            }}
            .greeting {{
                font-size: 16px;
                color: #1a1a1a;
                margin-bottom: 25px;
                line-height: 1.8;
            }}
            .message-box {{
                background-color: #fff5f0;
                border-left: 4px solid #ff8c00;
                padding: 20px;
                margin: 30px 0;
                border-radius: 2px;
            }}
            .message-box p {{
                color: #333;
                font-size: 15px;
                line-height: 1.8;
                margin: 0;
            }}
            .code-section {{
                background-color: #fafafa;
                padding: 30px;
                text-align: center;
                margin: 30px 0;
                border-radius: 2px;
            }}
            .code-label {{
                font-size: 12px;
                color: #666;
                text-transform: uppercase;
                letter-spacing: 1px;
                font-weight: 700;
                margin-bottom: 15px;
            }}
            .reset-code {{
                font-size: 36px;
                font-weight: 700;
                color: #ff8c00;
                letter-spacing: 5px;
                font-family: 'Courier New', monospace;
                word-spacing: 10px;
            }}
            .code-warning {{
                font-size: 13px;
                color: #999;
                margin-top: 15px;
                font-style: italic;
            }}
            .action-section {{
                margin: 35px 0;
                text-align: center;
            }}
            .cta-button {{
                display: inline-block;
                background-color: #ff8c00;
                color: #ffffff;
                padding: 15px 45px;
                text-decoration: none;
                border-radius: 2px;
                font-weight: 700;
                font-size: 15px;
                letter-spacing: 0.5px;
                transition: all 0.3s ease;
                border: 2px solid #ff8c00;
            }}
            .cta-button:hover {{
                background-color: #e67e00;
                border-color: #e67e00;
            }}
            .steps {{
                background-color: #fafafa;
                padding: 20px;
                margin: 30px 0;
                border-radius: 2px;
            }}
            .steps-title {{
                font-size: 14px;
                font-weight: 700;
                color: #1a1a1a;
                text-transform: uppercase;
                letter-spacing: 1px;
                margin-bottom: 15px;
            }}
            .step {{
                margin: 12px 0;
                padding-left: 25px;
                position: relative;
                font-size: 14px;
                color: #333;
                line-height: 1.6;
            }}
            .step:before {{
                content: '';
                position: absolute;
                left: 0;
                top: 3px;
                width: 8px;
                height: 8px;
                background-color: #ff8c00;
                border-radius: 50%;
            }}
            .divider {{
                height: 1px;
                background-color: #efefef;
                margin: 30px 0;
            }}
            .security-warning {{
                background-color: #fff3cd;
                border-left: 4px solid #ff8c00;
                padding: 15px;
                margin: 20px 0;
                border-radius: 2px;
                font-size: 13px;
                color: #333;
            }}
            .footer {{
                background-color: #f5f5f5;
                padding: 30px;
                text-align: center;
                border-top: 1px solid #efefef;
                font-size: 12px;
                color: #666;
                line-height: 1.8;
            }}
            .footer-title {{
                font-weight: 700;
                color: #1a1a1a;
                margin-bottom: 10px;
                font-size: 14px;
            }}
            .footer-links {{
                margin: 15px 0;
            }}
            .footer-links a {{
                color: #ff8c00;
                text-decoration: none;
                margin: 0 10px;
                font-weight: 600;
            }}
            .copyright {{
                color: #999;
                margin-top: 15px;
                font-size: 11px;
            }}
        </style>
    </head>
    <body>
        <div class="wrapper">
            <div class="container">
                <div class="header">
                    <div class="header-title">GoldenStudio</div>
                    <div class="header-subtitle">Réinitialisation de Mot de Passe</div>
                </div>
                
                <div class="content">
                    <div class="greeting">
                        Bonjour,
                    </div>
                    
                    <div class="message-box">
                        <p>Nous avons reçu une demande de réinitialisation de mot de passe pour votre compte GoldenStudio. Utilisez le code ci-dessous pour réinitialiser votre mot de passe.</p>
                    </div>
                    
                    <div class="code-section">
                        <div class="code-label">Votre Code de Réinitialisation</div>
                        <div class="reset-code">{reset_code}</div>
                        <div class="code-warning">Ce code expirera dans 15 minutes</div>
                    </div>
                    
                    <div class="action-section">
                        <a href="https://goldenstudio-eatech.cloud/reset-password?email={user_email}" class="cta-button">Réinitialiser mon Mot de Passe</a>
                    </div>
                    
                    <div class="steps">
                        <div class="steps-title">Prochaines étapes</div>
                        <div class="step">Accédez à la page de réinitialisation de mot de passe</div>
                        <div class="step">Entrez le code à 6 chiffres ci-dessus</div>
                        <div class="step">Entrez votre nouveau mot de passe</div>
                        <div class="step">Connectez-vous avec vos nouvelles identifiants</div>
                    </div>
                    
                    <div class="security-warning">
                        <strong>Sécurité:</strong> Si vous n'avez pas demandé la réinitialisation de votre mot de passe, ignorez cet email et votre compte restera sécurisé. Ne partagez jamais votre code avec quiconque.
                    </div>
                    
                    <div class="divider"></div>
                    
                    <p style="color: #666; font-size: 13px; line-height: 1.8; margin: 20px 0;">
                        Si vous rencontrez des difficultés ou n'avez pas demandé cette réinitialisation, contactez notre équipe de support immédiatement.
                    </p>
                </div>
                
                <div class="footer">
                    <div class="footer-title">GoldenStudio</div>
                    <p>Votre partenaire pour des sessions photographiques professionnelles</p>
                    
                    <div class="footer-links">
                        <a href="https://goldenstudio-eatech.cloud">Notre Site</a>
                        <a href="mailto:support@goldenstudio-eatech.cloud">Support</a>
                        <a href="https://goldenstudio-eatech.cloud/contact">Contact</a>
                    </div>
                    
                    <div class="copyright">
                        © 2026 GoldenStudio. Tous droits réservés.
                    </div>
                </div>
            </div>
        </div>
    </body>
    </html>
    """
    
    return subject, html_message


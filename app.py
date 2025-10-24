from flask import Flask, request, jsonify
import os

app = Flask(__name__)

# O endpoint do Gmail será /gmail/resource
@app.route('/gmail/resource', methods=['GET'])
def gmail_resource():
    """
    Endpoint que simula a interação com o Gmail via MCP.
    """
    
    # Simulação de autenticação
    auth_header = request.headers.get('X-API-Key')
    if not auth_header or auth_header != 'DEMO_KEY':
        return jsonify({"status": "error", "message": "Autenticação falhou."}), 401
    
    if request.method == 'GET':
        # Simula a busca de recursos (ex: listar e-mails)
        action = request.args.get('action')
        
        if action == 'list_emails':
            # Em um servidor real, você usaria a API do Gmail aqui.
            return jsonify({
                "status": "success",
                "resource_type": "email_list",
                "emails": [
                    {"id": "email1", "subject": "Novo Lead: Documento Importante", "sender": "joao@silva.com"},
                    {"id": "email2", "subject": "Reunião de Equipe", "sender": "equipe@empresa.com"}
                ]
            })
        
        return jsonify({"status": "error", "message": "Ação GET não suportada ou não especificada."}), 400

@app.route('/health', methods=['GET'])
def health_check():
    """Endpoint simples para verificar se o servidor está rodando."""
    return "OK", 200

if __name__ == '__main__':
    app.run(debug=True, host='0.0.0.0', port=os.environ.get('PORT', 5000))


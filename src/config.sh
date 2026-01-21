sudo apt update
sudo apt upgrade

sudo apt install python3-venv

python3 -m venv .fastapi_env
source .fastapi_env/bin/activate

pip install "fastapi[standard]"
pip install context

SERVICE_NAME=fast_api
WORKING_DIR=/media/lydia-chheng/0EF23A80F23A6BD9/tp_os/fast_api/src

SERVICE_NAME=fast_api
WORKING_DIR=/media/lydia-chheng/0EF23A80F23A6BD9/tp_os/fast_api/src

cat <<EOF | sudo tee /etc/systemd/system/${SERVICE_NAME}.service > /dev/null
[Unit]
Description=${SERVICE_NAME} service
After=network.target

[Service]
Type=simple
User=$(whoami)
WorkingDirectory=${WORKING_DIR}
ExecStart=${WORKING_DIR}/.fastapi_env/bin/python -m uvicorn main:app --host 0.0.0.0 --port 8000
Restart=always

[Install]
WantedBy=multi-user.target
EOF


systemctl daemon-reexec
systemctl daemon-reload
systemctl enable ${SERVICE_NAME}.service
systemctl start ${SERVICE_NAME}.service

systemctl status ${SERVICE_NAME}.service
uvicorn main:app --host 0.0.0.0 --port 8000
fastapi dev main.py --host 0.0.0.0 --port 8000
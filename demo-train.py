import os
# --- 在所有其他 import 之前设置代理 ---
# 替换成你自己的代理地址和端口
proxy_address = "http://127.0.0.1:10808"
os.environ['HTTP_PROXY'] = proxy_address
os.environ['HTTPS_PROXY'] = proxy_address
# ------------------------------------

from anomalib.data import MVTecAD
from anomalib.models import Patchcore
from anomalib.engine import Engine

def main():
    # Initialize components
    datamodule = MVTecAD()
    model = Patchcore()
    engine = Engine()

    # Train the model
    engine.fit(datamodule=datamodule, model=model)

if __name__ == '__main__':
    main()
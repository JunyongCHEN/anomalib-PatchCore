from anomalib.data import MVTecAD
from anomalib.models import Patchcore
from anomalib.engine import Engine

# Load model and make predictions
predictions = engine.predict(
    datamodule=datamodule,
    model=model,
    ckpt_path="path/to/checkpoint.ckpt",
)
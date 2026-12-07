"""Explicit offline loading and opt-in one-time model provisioning."""
import os
from pathlib import Path

MODEL_ID='sentence-transformers/all-MiniLM-L6-v2'
LOCAL=Path(__file__).resolve().parents[2]/'models'/'all-MiniLM-L6-v2'

def load_model():
    from sentence_transformers import SentenceTransformer
    location=Path(os.environ.get('FAIRMATCH_MODEL_PATH',str(LOCAL)))
    try:
        return SentenceTransformer(str(location) if location.exists() else MODEL_ID,
                                   local_files_only=True,trust_remote_code=False)
    except (OSError,ValueError) as exc:
        raise RuntimeError('MiniLM model files are unavailable or incomplete. From the project root run '
                           'the existing Python environment with PYTHONPATH=src and '
                           'python -m fairmatch.model_loader --download once while online. '
                           'Alternatively set FAIRMATCH_MODEL_PATH to a complete local SentenceTransformer model. '
                           'No alternative scoring method has been substituted.') from exc

def provision():
    from sentence_transformers import SentenceTransformer
    # Reuse existing complete project or Hugging Face cache before accessing network.
    try:
        model=load_model()
    except RuntimeError:
        model=SentenceTransformer(MODEL_ID,trust_remote_code=False)
    LOCAL.parent.mkdir(parents=True,exist_ok=True)
    model.save_pretrained(str(LOCAL))
    print('Offline model saved:',LOCAL)

if __name__=='__main__':
    import argparse
    parser=argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--download',action='store_true')
    args=parser.parse_args()
    if args.download: provision()
    else: parser.error('Use --download to authorize provisioning')

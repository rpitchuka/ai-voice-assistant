# app.py
import argparse
import logging
import os
from dotenv import load_dotenv

import formatter
import llm
import stt
import tts
import audio_io

def parse_args():
    parser = argparse.ArgumentParser(description="Voice AI Assistant (Phase 0)")
    parser.add_argument("--local-llm", action="store_true",
                        help="Use local LLM instead of cloud (default: cloud)")
    parser.add_argument("--voice", type=str, default=os.getenv("VOICE_DEFAULT", "en-US-JennyNeural"),
                        help="Voice for TTS (used later phases)")
    parser.add_argument("--debug", action="store_true",
                        help="Enable verbose debug logging")
    return parser.parse_args()

def setup_logging(debug: bool):
    level = logging.DEBUG if debug else logging.INFO
    logging.basicConfig(
        level=level,
        format="%(asctime)s | %(levelname)s | %(name)s | %(message)s",
    )

def health_check():
    """Return a dict of basic readiness signals."""
    checks = {
        "python_ok": True,
        "env_loaded": bool(os.getenv("RUN_MODE", "")),
        "modules_ok": all([
            hasattr(formatter, "__file__"),
            hasattr(llm, "__file__"),
            hasattr(stt, "__file__"),
            hasattr(tts, "__file__"),
            hasattr(audio_io, "__file__"),
        ])
    }
    return checks

def main():
    load_dotenv()  # loads .env if present
    args = parse_args()
    setup_logging(args.debug)

    logging.info("Starting Voice AI Assistant (Phase 0)")
    logging.info(f"local_llm={args.local_llm}, voice={args.voice}, debug={args.debug}")

    checks = health_check()
    for k, v in checks.items():
        logging.info(f"HealthCheck {k}: {'OK' if v else 'FAIL'}")

    all_ok = all(checks.values())
    if all_ok:
        logging.info("Pipeline skeleton ready.")
        print("pipeline ready")  # used by tests
        exit(0)
    else:
        logging.error("Health checks failed.")
        exit(1)

if __name__ == "__main__":
    main()

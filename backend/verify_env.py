import sys
import os

log_file = "verify.log"

def log(msg):
    with open(log_file, "a") as f:
        f.write(msg + "\n")
        f.flush()

# Clear log
with open(log_file, "w") as f:
    pass

log(f"Python version: {sys.version}")

try:
    log("Importing flask...")
    import flask
    log(f"Version: {flask.__version__}")
    log("✅ Flask imported")
except ImportError as e:
    log(f"❌ Flask failed: {e}")
except Exception as e:
    log(f"❌ Flask error: {e}")

try:
    log("Importing flask_cors...")
    import flask_cors
    log("✅ flask_cors imported")
except ImportError as e:
    log(f"❌ flask_cors failed: {e}")
except Exception as e:
    log(f"❌ flask_cors error: {e}")

try:
    log("Importing numpy...")
    import numpy
    log("✅ numpy imported")
except ImportError as e:
    log(f"❌ numpy failed: {e}")
except Exception as e:
    log(f"❌ numpy error: {e}")

try:
    log("Importing tensorflow (this might crash)...")
    import tensorflow
    log("✅ tensorflow imported")
except ImportError as e:
    log(f"❌ tensorflow failed: {e}")
except Exception as e:
    log(f"❌ tensorflow error: {e}")

try:
    log("Importing local modules...")
    import llm_model
    import numerology_engine
    import subscription_manager
    log("✅ Local modules imported")
except ImportError as e:
    log(f"❌ Local modules failed: {e}")
except Exception as e:
    log(f"❌ Local modules error: {e}")

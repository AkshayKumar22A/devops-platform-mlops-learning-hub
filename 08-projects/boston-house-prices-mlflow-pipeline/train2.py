"""Compatibility entry point for the original Kernel Ridge branch."""

from train import main


if __name__ == "__main__":
    main(["--model", "kernel-ridge"])

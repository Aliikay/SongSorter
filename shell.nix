{
  system ? builtins.currentSystem,
  pkgs ?
    import <nixpkgs> {
      inherit system;
    },
}:
pkgs.mkShell {
  venvDir = "./.venv";

  buildInputs = with pkgs; [
    python312
    python3Packages.venvShellHook
  ];

  packages = with pkgs; [
    python312
    python312Packages.tkinter
    python312Packages.python-lsp-server
    python312Packages.jedi
  ];

  postVenvCreation = ''
    pip install -r ${./requirements.txt}
  '';

  shellHook = ''
    venvShellHook
  '';

  LD_LIBRARY_PATH = "${pkgs.stdenv.cc.cc.lib}/lib";
}

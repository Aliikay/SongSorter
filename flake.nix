{
  description = "A Nix-flake-based Rust development environment";

  inputs = {
    nixpkgs.url = "github:nixos/nixpkgs/nixos-26.05";
  };

  outputs = { self, nixpkgs }: let
    system = "x86_64-linux";
    pkgs = import nixpkgs { inherit system; };
    requiredPackages = with pkgs; [
	mpv

        python3Packages.venvShellHook
	python312
	python312Packages.python-lsp-server
	python312Packages.jedi
    ];
  in {
    devShells.x86_64-linux.default = pkgs.mkShell {
      venvDir = "./.venv";
      buildInputs = requiredPackages;

      postVenvCreation = ''
	pip install -r ${./requirements.txt}
      '';

      shellHook = ''
	venvShellHook
      '';

      LD_LIBRARY_PATH = "${pkgs.stdenv.cc.cc.lib}/lib";
    };
  };
}

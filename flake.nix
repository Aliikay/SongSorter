{
  description = "A Nix-flake-based Rust development environment";

  inputs = {
    nixpkgs.url = "github:nixos/nixpkgs/nixos-unstable";
  };

  outputs = inputs: let
    supportedSystems = ["x86_64-linux"]; # "aarch64-linux" "x86_64-darwin" "aarch64-darwin" ];
  in {
    devShells = forEachSupportedSystem (
      {pkgs}: let
        required-packages = with pkgs; [
	  mpv
	  
          python312
	  python312Packages.tkinter
	  python312Packages.python-lsp-server
	  python312Packages.jedi
        ];
      in {
        default = pkgs.mkShell {
          packages = required-packages;

          env = {
            LD_LIBRARY_PATH = pkgs.lib.makeLibraryPath required-packages;
          };
        };
      }
    );
  };
}

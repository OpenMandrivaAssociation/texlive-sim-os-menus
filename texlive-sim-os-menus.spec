%global tl_name sim-os-menus
%global tl_revision 75975

Name:		texlive-%{tl_name}
Epoch:		1
Version:	0.1.9
Release:	%{tl_revision}.1
Summary:	Insert terminal or context menu or viewers like in an OS
Group:		Publishing
URL:		https://www.ctan.org/tex-archive/macros/latex/contrib/sim-os-menus
License:	lppl1.3c
Source0:	https://mirrors.ctan.org/systems/texlive/tlnet/archive/sim-os-menus.r%{tl_revision}.tar.xz
Source1:	https://mirrors.ctan.org/systems/texlive/tlnet/archive/sim-os-menus.doc.r%{tl_revision}.tar.xz
BuildArch:	noarch
BuildSystem:	texlive
Provides:	texlive(%{tl_name}) = %{tl_revision}

%description
This is a package to present, like in an OS: a fake terminal (with
tcolorbox); a fake context menu with sub-menus (with TikZ); a fake
viewer (with tcolorbox).


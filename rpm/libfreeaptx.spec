Name:       libfreeaptx
Summary:    Free implementation of Audio Processing Technology codec (aptX)
Version:    0.2.2
Release:    0
Group:      Applications
License:    LGPLv2
URL:        https://github.com/iamthehorker/libfreeaptx
Source0:    %{name}-%{version}.tar.gz

Requires(post): /sbin/ldconfig
Requires(postun): /sbin/ldconfig
BuildRequires:  make

%description
%{summary}.

%package devel
Summary:    Development files for %{name}
Group:      Development
Requires:   %{name} = %{version}-%{release}

%description devel
%{summary}.

%package -n freeaptx-tools
Summary:    Utilities for %{name}
Group:      Applications
Requires:   %{name} = %{version}-%{release}

%description -n freeaptx-tools
%{summary}.

%prep
%autosetup -n %{name}-%{version}/upstream

# don't strip binaries
sed -i '/^LDFLAGS = -s/d' Makefile

%build
%make_build

%install
make PREFIX=%{_prefix} LIBDIR=%{_lib} PKGDIR=%{_lib}/pkgconfig DESTDIR=%{buildroot} install

%post -p /sbin/ldconfig

%postun -p /sbin/ldconfig

%files
%license COPYING
%{_libdir}/*.so.*

%files devel
%{_libdir}/*.so
%{_includedir}/*
%{_libdir}/pkgconfig/*pc

%files -n freeaptx-tools
%{_bindir}/*

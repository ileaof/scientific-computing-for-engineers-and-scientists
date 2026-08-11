# Build all C++ and Fortran examples into build/
# (override CXX/FC/flags on the command line if desired)
ifeq ($(origin CXX),default)
CXX := g++
endif
ifeq ($(origin FC),default)
FC := gfortran
endif
CXXFLAGS ?= -O3 -march=native -std=c++20
FFLAGS   ?= -O3 -march=native

CPP_SRC := $(shell find . -name '*.cpp')
F90_SRC := $(shell find . -name '*.f90')
CPP_BIN := $(patsubst ./%.cpp,build/%,$(CPP_SRC))
F90_BIN := $(patsubst ./%.f90,build/%,$(F90_SRC))

all: $(CPP_BIN) $(F90_BIN)

build/%: %.cpp
	@mkdir -p $(dir $@)
	$(CXX) $(CXXFLAGS) $< -o $@

build/%: %.f90
	@mkdir -p $(dir $@)
	$(FC) $(FFLAGS) $< -o $@

clean:
	rm -rf build

.PHONY: all clean

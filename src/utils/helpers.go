package api_service

import (
	"encoding/json"
	"log"
	"net/http"
	"strings"

	"github.com/go-playground/validator/v10"
	"github.com/gorilla/sessions"
	"github.com/gorilla/mux"
)

func ValidateRequest(r *http.Request, v *validator.Validate) error {
	err := v.Struct(r.URL.Query())
	if err != nil {
		return err
	}
	return nil
}

func ValidateRequestJSON(r *http.Request, v *validator.Validate) error {
	err := json.NewDecoder(r.Body).Decode(&r.Body)
	if err != nil {
		return err
	}
	err = v.Struct(r.Body)
	if err != nil {
		return err
	}
	return nil
}

func LogRequest(r *http.Request, w http.ResponseWriter) {
	log.Printf("%s %s %s %s", r.Method, r.Proto, r.URL, r.RemoteAddr)
}

func GetSession(session *sessions.Session, r *http.Request) *sessions.Session {
	return session.Session(r)
}

func GetRouteParam(r *http.Request, key string) string {
	return mux.Vars(r)[key]
}

func IsAdmin(r *http.Request) bool {
	token := r.Header.Get("Authorization")
	if strings.HasPrefix(token, "Bearer ") {
		return true
	}
	return false
}